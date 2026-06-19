import os
import json
from flask import Flask, render_template, request, redirect, url_for, flash, make_response
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from pdf_generator import generate_character_pdf
from spells_data import MAGIAS, DESCRICOES_CARACTERISTICAS

# Inicialização do app
app = Flask(__name__)
app.config['MASTER_PASSWORD'] = os.environ.get('MASTER_PASSWORD', 'senha-mestra-dm-2025')
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'chave-secreta-local-mude-aqui')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///characters.db'
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# ========== DADOS DO JOGO ==========
RACES = {
    'Humano': {
        'bonus': {'for': 1, 'des': 1, 'con': 1, 'int': 1, 'sab': 1, 'car': 1},
        'traits': ['Versatilidade: +1 em todos os atributos'],
        'subraces': []
    },
    'Elfo': {
        'bonus': {'des': 2},
        'traits': ['Visão no Escuro', 'Sentidos Aguçados', 'Ancestral Feérico', 'Transe'],
        'subraces': [
            {'name': 'Alto Elfo', 'bonus': {'int': 1}, 'traits': ['Truque (Mago)']},
            {'name': 'Elfo da Floresta', 'bonus': {'sab': 1}, 'traits': ['Pés Ligeiros']}
        ]
    },
    'Anão': {
        'bonus': {'con': 2},
        'traits': ['Visão no Escuro', 'Resiliência Anã', 'Treinamento Anão'],
        'subraces': [
            {'name': 'Anão da Montanha', 'bonus': {'for': 2}, 'traits': ['Treinamento com Armaduras']},
            {'name': 'Anão da Colina', 'bonus': {'sab': 1}, 'traits': ['Tenacidade Anã']}
        ]
    },
    'Halfling': {
        'bonus': {'des': 2},
        'traits': ['Sortudo', 'Corajoso', 'Agilidade Halfling'],
        'subraces': [
            {'name': 'Pés Leves', 'bonus': {'car': 1}, 'traits': ['Furtividade Natural']},
            {'name': 'Robusto', 'bonus': {'con': 1}, 'traits': ['Resiliência dos Robustos']}
        ]
    },
    'Meio-Elfo': {
        'bonus': {'car': 2, 'des': 1, 'con': 1},
        'traits': ['Visão no Escuro', 'Ancestral Feérico', 'Versatilidade em Perícias'],
        'subraces': []
    },
    'Meio-Orc': {
        'bonus': {'for': 2, 'con': 1},
        'traits': ['Visão no Escuro', 'Ameaçador', 'Resistência Implacável', 'Ataques Selvagens'],
        'subraces': []
    },
    'Draconato': {
        'bonus': {'for': 2, 'car': 1},
        'traits': ['Arma de Sopro', 'Resistência a Dano'],
        'subraces': []
    },
    'Gnomo': {
        'bonus': {'int': 2},
        'traits': ['Visão no Escuro', 'Astúcia Gnômica'],
        'subraces': [
            {'name': 'Gnomo da Floresta', 'bonus': {'des': 1}, 'traits': ['Falar com Bestas Pequenas']},
            {'name': 'Gnomo das Rochas', 'bonus': {'con': 1}, 'traits': ['Engenhosidade de Artífice']}
        ]
    },
    'Tiefling': {
        'bonus': {'car': 2, 'int': 1},
        'traits': ['Visão no Escuro', 'Resistência Infernal', 'Magia Infernal'],
        'subraces': []
    }
}

CLASSES = {
    'Bárbaro': {
        'hit_die': 12, 'skills_num': 2,
        'skills_list': ['Adestrar Animais', 'Atletismo', 'Intimidação', 'Natureza', 'Percepção', 'Sobrevivência'],
        'saves': ['Força', 'Constituição'],
        'features': {1: ['Fúria', 'Defesa sem Armadura'], 2: ['Ataque Descuidado', 'Sentido de Perigo'], 3: ['Caminho Primitivo']},
        'subclasses': ['Caminho do Berserker', 'Caminho do Guerreiro Totêmico']
    },
    'Bardo': {
        'hit_die': 8, 'skills_num': 3,
        'skills_list': ['Acrobacia', 'Arcanismo', 'Atletismo', 'Atuação', 'Enganação', 'Furtividade', 'História', 'Intimidação', 'Intuição', 'Investigação', 'Medicina', 'Natureza', 'Percepção', 'Persuasão', 'Prestidigitação', 'Religião', 'Sobrevivência'],
        'saves': ['Destreza', 'Carisma'],
        'features': {1: ['Inspiração de Bardo'], 2: ['Versatilidade'], 3: ['Colégio de Bardo']},
        'subclasses': ['Colégio do Conhecimento', 'Colégio da Bravura']
    },
    'Bruxo': {
        'hit_die': 8, 'skills_num': 2,
        'skills_list': ['Arcanismo', 'Enganação', 'História', 'Intimidação', 'Investigação', 'Natureza', 'Religião'],
        'saves': ['Sabedoria', 'Carisma'],
        'features': {1: ['Patrono Sobrenatural', 'Magia de Pacto'], 2: ['Invocações Sobrenaturais'], 3: ['Dádiva do Pacto']},
        'subclasses': ['O Arquifada', 'O Corruptor', 'O Grande Antigo']
    },
    'Clérigo': {
        'hit_die': 8, 'skills_num': 2,
        'skills_list': ['História', 'Intuição', 'Medicina', 'Persuasão', 'Religião'],
        'saves': ['Sabedoria', 'Carisma'],
        'features': {1: ['Domínio Divino', 'Canalizar Divindade'], 2: ['Canalizar Divindade (2 usos)'], 3: ['Domínio Divino (aprimoramento)']},
        'subclasses': ['Domínio da Vida', 'Domínio da Guerra', 'Domínio da Luz']
    },
    'Druida': {
        'hit_die': 8, 'skills_num': 2,
        'skills_list': ['Arcanismo', 'Adestrar Animais', 'Intuição', 'Medicina', 'Natureza', 'Percepção', 'Religião', 'Sobrevivência'],
        'saves': ['Inteligência', 'Sabedoria'],
        'features': {1: ['Magia'], 2: ['Forma Selvagem', 'Círculo Druídico'], 3: ['Círculo Druídico (aprimoramento)']},
        'subclasses': ['Círculo da Terra', 'Círculo da Lua']
    },
    'Feiticeiro': {
        'hit_die': 6, 'skills_num': 2,
        'skills_list': ['Arcanismo', 'Enganação', 'Intuição', 'Intimidação', 'Persuasão', 'Religião'],
        'saves': ['Constituição', 'Carisma'],
        'features': {1: ['Origem Feiticeira', 'Pontos de Feitiçaria'], 2: ['Fonte de Magia'], 3: ['Metamagia']},
        'subclasses': ['Linhagem Dracônica', 'Magia Selvagem']
    },
    'Guerreiro': {
        'hit_die': 10, 'skills_num': 2,
        'skills_list': ['Acrobacia', 'Adestrar Animais', 'Atletismo', 'História', 'Intimidação', 'Intuição', 'Percepção', 'Sobrevivência'],
        'saves': ['Força', 'Constituição'],
        'features': {1: ['Estilo de Luta', 'Segundo Fôlego'], 2: ['Surto de Ação'], 3: ['Arquétipo Marcial']},
        'subclasses': ['Campeão', 'Mestre de Batalha', 'Cavaleiro Arcano']
    },
    'Ladino': {
        'hit_die': 8, 'skills_num': 4,
        'skills_list': ['Acrobacia', 'Atletismo', 'Atuação', 'Enganação', 'Furtividade', 'Intimidação', 'Intuição', 'Investigação', 'Percepção', 'Persuasão', 'Prestidigitação'],
        'saves': ['Destreza', 'Inteligência'],
        'features': {1: ['Especialização', 'Ataque Furtivo (1d6)', 'Gíria de Ladrão'], 2: ['Ação Ardilosa'], 3: ['Arquétipo de Ladino']},
        'subclasses': ['Ladrão', 'Assassino', 'Trapaceiro Arcano']
    },
    'Mago': {
        'hit_die': 6, 'skills_num': 2,
        'skills_list': ['Arcanismo', 'História', 'Intuição', 'Investigação', 'Medicina', 'Religião'],
        'saves': ['Inteligência', 'Sabedoria'],
        'features': {1: ['Recuperação Arcana'], 2: ['Tradição Arcana'], 3: ['Tradição Arcana (aprimoramento)']},
        'subclasses': ['Escola de Evocação', 'Escola de Necromancia', 'Escola de Adivinhação']
    },
    'Monge': {
        'hit_die': 8, 'skills_num': 2,
        'skills_list': ['Acrobacia', 'Atletismo', 'Furtividade', 'História', 'Intuição', 'Religião'],
        'saves': ['Força', 'Destreza'],
        'features': {1: ['Artes Marciais', 'Defesa sem Armadura'], 2: ['Ki', 'Movimento sem Armadura'], 3: ['Tradição Monástica']},
        'subclasses': ['Caminho da Mão Aberta', 'Caminho das Sombras', 'Caminho dos Quatro Elementos']
    },
    'Paladino': {
        'hit_die': 10, 'skills_num': 2,
        'skills_list': ['Atletismo', 'Intuição', 'Intimidação', 'Medicina', 'Persuasão', 'Religião'],
        'saves': ['Sabedoria', 'Carisma'],
        'features': {1: ['Sentido Divino', 'Imposição de Mãos'], 2: ['Estilo de Luta', 'Magia Divina', 'Destruição Divina'], 3: ['Juramento Sagrado']},
        'subclasses': ['Juramento de Devoção', 'Juramento de Vingança', 'Juramento dos Anciãos']
    },
    'Patrulheiro': {
        'hit_die': 10, 'skills_num': 3,
        'skills_list': ['Adestrar Animais', 'Atletismo', 'Furtividade', 'Intuição', 'Investigação', 'Natureza', 'Percepção', 'Sobrevivência'],
        'saves': ['Força', 'Destreza'],
        'features': {1: ['Inimigo Favorito', 'Explorador Natural'], 2: ['Estilo de Luta', 'Magia'], 3: ['Arquétipo de Patrulheiro']},
        'subclasses': ['Caçador', 'Mestre das Feras']
    }
}

ALIGNMENTS = [
    'Leal e Bom', 'Neutro e Bom', 'Caótico e Bom',
    'Leal e Neutro', 'Neutro', 'Caótico e Neutro',
    'Leal e Mau', 'Neutro e Mau', 'Caótico e Mau'
]

BACKGROUNDS = {
    'Acólito': {'skills': ['Intuição', 'Religião']},
    'Artesão': {'skills': ['Investigação', 'Persuasão']},
    'Charlatão': {'skills': ['Enganação', 'Prestidigitação']},
    'Criminoso': {'skills': ['Enganação', 'Furtividade']},
    'Eremita': {'skills': ['Medicina', 'Religião']},
    'Forasteiro': {'skills': ['Atletismo', 'Sobrevivência']},
    'Herói do Povo': {'skills': ['Adestrar Animais', 'Sobrevivência']},
    'Marinheiro': {'skills': ['Atletismo', 'Percepção']},
    'Nobre': {'skills': ['História', 'Persuasão']},
    'Órfão': {'skills': ['Furtividade', 'Sobrevivência']},
    'Sábio': {'skills': ['Arcanismo', 'História']},
    'Soldado': {'skills': ['Atletismo', 'Intimidação']}
}

SKILL_LIST = ['Acrobacia', 'Arcanismo', 'Adestrar Animais', 'Atletismo', 'Atuação', 'Enganação',
              'Furtividade', 'História', 'Intimidação', 'Intuição', 'Investigação', 'Medicina',
              'Natureza', 'Percepção', 'Persuasão', 'Prestidigitação', 'Religião', 'Sobrevivência']

# ========== MODELOS ==========
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    characters = db.relationship('Character', backref='user', lazy=True)

class Character(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    race = db.Column(db.String(50), nullable=False)
    subrace = db.Column(db.String(50), default='')
    class_name = db.Column(db.String(50), nullable=False)
    level = db.Column(db.Integer, nullable=False, default=1)
    subclass = db.Column(db.String(50), default='')
    background = db.Column(db.String(50), nullable=False)
    alignment = db.Column(db.String(50), nullable=False)
    strength = db.Column(db.Integer, nullable=False)
    dexterity = db.Column(db.Integer, nullable=False)
    constitution = db.Column(db.Integer, nullable=False)
    intelligence = db.Column(db.Integer, nullable=False)
    wisdom = db.Column(db.Integer, nullable=False)
    charisma = db.Column(db.Integer, nullable=False)
    max_hp = db.Column(db.Integer, nullable=False)
    armor_class = db.Column(db.Integer, default=10)
    speed = db.Column(db.Integer, default=30)
    skills = db.Column(db.Text, default='[]')
    equipment = db.Column(db.Text, default='')
    spells = db.Column(db.Text, default='')
    features = db.Column(db.Text, default='[]')
    personality_traits = db.Column(db.Text, default='')
    ideals = db.Column(db.Text, default='')
    bonds = db.Column(db.Text, default='')
    flaws = db.Column(db.Text, default='')

    def get_skills(self):
        return json.loads(self.skills) if self.skills else []

    def get_features(self):
        return json.loads(self.features) if self.features else []

    def get_modifier(self, value):
        return (value - 10) // 2

# ========== FUNÇÃO AUXILIAR PARA MAGIAS ==========
def get_max_spell_level(class_name, level):
    """Retorna o nível máximo de magia que a classe pode conjurar no dado nível do personagem."""
    full_casters = ["Bardo", "Bruxo", "Clérigo", "Druida", "Feiticeiro", "Mago"]
    half_casters = ["Paladino", "Patrulheiro"]
    if class_name in full_casters:
        if level >= 1:
            return (level + 1) // 2  # 1º nível: 1; 3º nível: 2
        return 0
    elif class_name in half_casters:
        if level >= 2:
            return 1  # até nível 4, só 1º círculo
        return 0
    return 0

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ========== ROTAS ==========
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        if username.lower() == 'dm':
            flash('Nome de usuário reservado.', 'danger')
            return render_template('register.html')
        password = request.form.get('password', '')
        if not username or not password:
            flash('Usuário e senha são obrigatórios.', 'danger')
            return render_template('register.html')
        if User.query.filter_by(username=username).first():
            flash('Nome de usuário já existe.', 'danger')
            return render_template('register.html')
        user = User(username=username, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        flash('Cadastro realizado com sucesso! Faça login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Credenciais inválidas.', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    characters = Character.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', characters=characters)

@app.route('/dm')
@login_required
def dm_dashboard():
    if current_user.username != 'dm':
        flash('Acesso negado.', 'danger')
        return redirect(url_for('dashboard'))
    users = User.query.all()
    # Carrega todos os personagens, agrupados por usuário
    data = []
    for user in users:
        if user.username != 'dm':
            chars = Character.query.filter_by(user_id=user.id).all()
            data.append({'user': user, 'characters': chars})
    return render_template('dm_dashboard.html', data=data)

@app.route('/character/new', methods=['GET', 'POST'])
@login_required
def new_character():
    if request.method == 'POST':
        try:
            name = request.form['name']
            race = request.form['race']
            subrace = request.form.get('subrace', '')
            class_name = request.form['class_name']
            level = int(request.form['level'])
            subclass = request.form.get('subclass', '')
            background = request.form['background']
            alignment = request.form['alignment']
            strength = int(request.form['strength'])
            dexterity = int(request.form['dexterity'])
            constitution = int(request.form['constitution'])
            intelligence = int(request.form['intelligence'])
            wisdom = int(request.form['wisdom'])
            charisma = int(request.form['charisma'])
            max_hp = int(request.form['max_hp'])
            armor_class = int(request.form.get('armor_class', 10))
            speed = int(request.form.get('speed', 30))
            selected_skills = request.form.getlist('skills')
            equipment = request.form.get('equipment', '')
            spells = request.form.get('spells', '')
            personality_traits = request.form.get('personality_traits', '')
            ideals = request.form.get('ideals', '')
            bonds = request.form.get('bonds', '')
            flaws = request.form.get('flaws', '')

            # Coleta automática de características
            features = []
            race_data = RACES.get(race)
            if race_data:
                features.extend(race_data['traits'])
                if subrace:
                    for sr in race_data.get('subraces', []):
                        if sr['name'] == subrace:
                            features.extend(sr['traits'])
                            break
            class_data = CLASSES.get(class_name)
            if class_data:
                for lvl in range(1, level+1):
                    if lvl in class_data['features']:
                        features.extend(class_data['features'][lvl])
                if subclass and level >= 3:
                    features.append(f'Arquétipo: {subclass}')

            character = Character(
                user_id=current_user.id,
                name=name, race=race, subrace=subrace,
                class_name=class_name, level=level, subclass=subclass,
                background=background, alignment=alignment,
                strength=strength, dexterity=dexterity, constitution=constitution,
                intelligence=intelligence, wisdom=wisdom, charisma=charisma,
                max_hp=max_hp, armor_class=armor_class, speed=speed,
                skills=json.dumps(selected_skills),
                equipment=equipment, spells=spells,
                features=json.dumps(features),
                personality_traits=personality_traits,
                ideals=ideals, bonds=bonds, flaws=flaws
            )
            db.session.add(character)
            db.session.commit()
            flash('Personagem criado com sucesso!', 'success')
            return redirect(url_for('dashboard'))
        except Exception as e:
            flash(f'Erro ao criar personagem: {str(e)}', 'danger')
            return render_template('create_character.html', races=RACES, classes=CLASSES,
                                   backgrounds=BACKGROUNDS, alignments=ALIGNMENTS,
                                   skills_list=SKILL_LIST, character=None)

    return render_template('create_character.html', races=RACES, classes=CLASSES,
                           backgrounds=BACKGROUNDS, alignments=ALIGNMENTS,
                           skills_list=SKILL_LIST, character=None)

@app.route('/character/<int:id>')
@login_required
def view_character(id):
    character = Character.query.get_or_404(id)
    if character.user_id != current_user.id and current_user.username != 'dm':
        flash('Acesso negado.', 'danger')
        return redirect(url_for('dashboard'))
    return render_template('character_sheet.html', character=character, SKILL_LIST=SKILL_LIST)

@app.route('/character/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_character(id):
    character = Character.query.get_or_404(id)
    if character.user_id != current_user.id and current_user.username != 'dm':
        flash('Acesso negado.', 'danger')
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        try:
            character.name = request.form['name']
            character.race = request.form['race']
            character.subrace = request.form.get('subrace', '')
            character.class_name = request.form['class_name']
            character.level = int(request.form['level'])
            character.subclass = request.form.get('subclass', '')
            character.background = request.form['background']
            character.alignment = request.form['alignment']
            character.strength = int(request.form['strength'])
            character.dexterity = int(request.form['dexterity'])
            character.constitution = int(request.form['constitution'])
            character.intelligence = int(request.form['intelligence'])
            character.wisdom = int(request.form['wisdom'])
            character.charisma = int(request.form['charisma'])
            character.max_hp = int(request.form['max_hp'])
            character.armor_class = int(request.form.get('armor_class', 10))
            character.speed = int(request.form.get('speed', 30))
            character.skills = json.dumps(request.form.getlist('skills'))
            character.equipment = request.form.get('equipment', '')
            character.spells = request.form.get('spells', '')
            character.personality_traits = request.form.get('personality_traits', '')
            character.ideals = request.form.get('ideals', '')
            character.bonds = request.form.get('bonds', '')
            character.flaws = request.form.get('flaws', '')

            features = []
            race_data = RACES.get(character.race)
            if race_data:
                features.extend(race_data['traits'])
                if character.subrace:
                    for sr in race_data.get('subraces', []):
                        if sr['name'] == character.subrace:
                            features.extend(sr['traits'])
                            break
            class_data = CLASSES.get(character.class_name)
            if class_data:
                for lvl in range(1, character.level+1):
                    if lvl in class_data['features']:
                        features.extend(class_data['features'][lvl])
                if character.subclass and character.level >= 3:
                    features.append(f'Arquétipo: {character.subclass}')
            character.features = json.dumps(features)

            db.session.commit()
            flash('Personagem atualizado com sucesso!', 'success')
            return redirect(url_for('view_character', id=character.id))
        except Exception as e:
            flash(f'Erro ao atualizar: {str(e)}', 'danger')

    return render_template('create_character.html', races=RACES, classes=CLASSES,
                           backgrounds=BACKGROUNDS, alignments=ALIGNMENTS,
                           skills_list=SKILL_LIST, character=character)

@app.route('/character/<int:id>/delete', methods=['POST'])
@login_required
def delete_character(id):
    character = Character.query.get_or_404(id)
    if character.user_id != current_user.id and current_user.username != 'dm':
        flash('Acesso negado.', 'danger')
        return redirect(url_for('dashboard'))
    db.session.delete(character)
    db.session.commit()
    flash('Personagem excluído.', 'info')
    return redirect(url_for('dashboard'))

@app.route('/character/<int:id>/pdf')
@login_required
def character_pdf(id):
    character = Character.query.get_or_404(id)
    if character.user_id != current_user.id and current_user.username != 'dm':
        flash('Acesso negado.', 'danger')
        return redirect(url_for('dashboard'))
    pdf = generate_character_pdf(character, RACES, CLASSES, MAGIAS, DESCRICOES_CARACTERISTICAS)
    response = make_response(pdf)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'inline; filename=ficha_{character.name}.pdf'
    return response

# ========== NOVA ROTA: API DE MAGIAS ==========
@app.route('/api/spells')
@login_required
def api_spells():
    class_name = request.args.get('class', '')
    level = int(request.args.get('level', 1))
    max_spell_level = get_max_spell_level(class_name, level)
    spells = []
    if max_spell_level > 0 and class_name:
        for nome, dados in MAGIAS.items():
            if dados['nivel'] <= max_spell_level and class_name in dados['classes']:
                spells.append({
                    'nome': nome,
                    'nivel': dados['nivel'],
                    'escola': dados['escola'],
                    'conjuracao': dados['conjuracao'],
                    'alcance': dados['alcance'],
                    'componentes': dados['componentes'],
                    'duracao': dados['duracao'],
                    'descricao': dados['descricao']
                })
    return {'spells': sorted(spells, key=lambda x: (x['nivel'], x['nome']))}

# Criar tabelas ao iniciar
with app.app_context():
    with app.app_context():
        db.create_all()
        # Cria ou atualiza o usuário Mestre (DM)
        dm_user = User.query.filter_by(username='dm').first()
        if dm_user:
            if not check_password_hash(dm_user.password_hash, app.config['MASTER_PASSWORD']):
                dm_user.password_hash = generate_password_hash(app.config['MASTER_PASSWORD'])
        else:
            dm_user = User(username='dm', password_hash=generate_password_hash(app.config['MASTER_PASSWORD']))
            db.session.add(dm_user)
        db.session.commit()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)