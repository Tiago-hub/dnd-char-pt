import io
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER
from spells_data import DESCRICOES_CARACTERISTICAS

def generate_character_pdf(character, races_data, classes_data, spells_data, descriptions=DESCRICOES_CARACTERISTICAS):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=1*cm, bottomMargin=1*cm)
    styles = getSampleStyleSheet()
    elements = []

    title_style = ParagraphStyle('Title', parent=styles['Title'], fontSize=18, leading=22, alignment=TA_CENTER)
    elements.append(Paragraph("Ficha de Personagem - D&D 5e", title_style))
    elements.append(Spacer(1, 0.5*cm))

    # Informações básicas
    data = [
        ['Nome:', character.name, 'Raça:', f"{character.race}{' (' + character.subrace + ')' if character.subrace else ''}"],
        ['Classe:', character.class_name, 'Nível:', str(character.level)],
        ['Subclasse:', character.subclass or '-', 'Antecedente:', character.background],
        ['Alinhamento:', character.alignment, '', '']
    ]
    table = Table(data, colWidths=[3*cm, 5.5*cm, 3*cm, 5.5*cm])
    table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('BACKGROUND', (0,1), (-1,-1), colors.white),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,0), (-1,-1), 10),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 0.5*cm))

    # Atributos
    attr_names = ['Força', 'Destreza', 'Constituição', 'Inteligência', 'Sabedoria', 'Carisma']
    attr_values = [character.strength, character.dexterity, character.constitution,
                   character.intelligence, character.wisdom, character.charisma]
    attr_mods = [f"+{character.get_modifier(v)}" if character.get_modifier(v) >= 0 else str(character.get_modifier(v)) for v in attr_values]

    attr_data = [['Atributo', 'Valor', 'Modificador']]
    for name, val, mod in zip(attr_names, attr_values, attr_mods):
        attr_data.append([name, str(val), mod])

    attr_table = Table(attr_data, colWidths=[4*cm, 4*cm, 4*cm])
    attr_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('ALIGN', (1,1), (-1,-1), 'CENTER'),
        ('FONTSIZE', (0,0), (-1,-1), 10),
    ]))
    elements.append(Paragraph("Atributos", styles['Heading2']))
    elements.append(attr_table)
    elements.append(Spacer(1, 0.5*cm))

    # Combate
    combat_data = [
        ['PV Máximo:', str(character.max_hp), 'Classe de Armadura:', str(character.armor_class)],
        ['Deslocamento:', f"{character.speed} pés", 'Iniciativa:', f"{character.get_modifier(character.dexterity)}"],
    ]
    combat_table = Table(combat_data, colWidths=[3*cm, 4*cm, 4*cm, 4*cm])
    combat_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONTSIZE', (0,0), (-1,-1), 10),
    ]))
    elements.append(Paragraph("Combate", styles['Heading2']))
    elements.append(combat_table)
    elements.append(Spacer(1, 0.5*cm))

    # Perícias
    skills = character.get_skills()
    skill_attr = {
        'Acrobacia': 'DES', 'Arcanismo': 'INT', 'Adestrar Animais': 'SAB', 'Atletismo': 'FOR',
        'Atuação': 'CAR', 'Enganação': 'CAR', 'Furtividade': 'DES', 'História': 'INT',
        'Intimidação': 'CAR', 'Intuição': 'SAB', 'Investigação': 'INT', 'Medicina': 'SAB',
        'Natureza': 'INT', 'Percepção': 'SAB', 'Persuasão': 'CAR', 'Prestidigitação': 'DES',
        'Religião': 'INT', 'Sobrevivência': 'SAB'
    }
    attr_map = {'FOR': character.strength, 'DES': character.dexterity, 'CON': character.constitution,
                'INT': character.intelligence, 'SAB': character.wisdom, 'CAR': character.charisma}

    skills_data = [['Perícia', 'Atributo', 'Bônus']]
    if skills:
        for skill in skills:
            attr_key = skill_attr.get(skill, 'INT')
            mod = character.get_modifier(attr_map.get(attr_key, 10))
            bonus = mod + 2  # Proficiência para níveis 1-4
            skills_data.append([skill, attr_key, f"+{bonus}" if bonus >= 0 else str(bonus)])
    else:
        skills_data.append(['Nenhuma', '-', '-'])

    skills_table = Table(skills_data, colWidths=[5*cm, 3*cm, 3*cm])
    skills_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('FONTSIZE', (0,0), (-1,-1), 9),
    ]))
    elements.append(Paragraph("Perícias Proficientes", styles['Heading2']))
    elements.append(skills_table)
    elements.append(Spacer(1, 0.5*cm))

    # Características (lista simples)
    features = character.get_features()
    elements.append(Paragraph("Características e Habilidades", styles['Heading2']))
    if features:
        for f in features:
            elements.append(Paragraph(f"• {f}", styles['Normal']))
    else:
        elements.append(Paragraph("Nenhuma característica listada.", styles['Normal']))
    elements.append(Spacer(1, 0.5*cm))

    # Equipamento
    elements.append(Paragraph("Equipamento", styles['Heading2']))
    if character.equipment.strip():
        for line in character.equipment.split('\n'):
            if line.strip():
                elements.append(Paragraph(f"• {line.strip()}", styles['Normal']))
    else:
        elements.append(Paragraph("Nenhum equipamento listado.", styles['Normal']))
    elements.append(Spacer(1, 0.5*cm))

    # Magias (lista simples)
    elements.append(Paragraph("Magias", styles['Heading2']))
    if character.spells.strip():
        for line in character.spells.split('\n'):
            if line.strip():
                elements.append(Paragraph(f"• {line.strip()}", styles['Normal']))
    else:
        elements.append(Paragraph("Nenhuma magia listada.", styles['Normal']))
    elements.append(Spacer(1, 0.5*cm))

    # Personalidade
    elements.append(Paragraph("Personalidade", styles['Heading2']))
    pers_data = [
        ['Traços:', character.personality_traits or '-'],
        ['Ideais:', character.ideals or '-'],
        ['Vínculos:', character.bonds or '-'],
        ['Falhas:', character.flaws or '-'],
    ]
    for label, text in pers_data:
        elements.append(Paragraph(f"<b>{label}</b> {text}", styles['Normal']))

    # ========== NOVA SEÇÃO: DESCRIÇÕES COMPLETAS PARA CONSULTA ==========
    elements.append(PageBreak())
    elements.append(Paragraph("Descrições Completas para Consulta", styles['Heading1']))
    elements.append(Spacer(1, 0.5*cm))

    # --- Características Raciais ---
    race = character.race
    subrace = character.subrace
    race_info = races_data.get(race, {})
    elements.append(Paragraph(f"Raça: {race}" + (f" ({subrace})" if subrace else ""), styles['Heading2']))
    traits = race_info.get('traits', [])
    if subrace:
        subrace_data = next((sr for sr in race_info.get('subraces', []) if sr['name'] == subrace), None)
        if subrace_data:
            traits += subrace_data.get('traits', [])

    if traits:
        for trait in traits:
            desc = DESCRICOES_CARACTERISTICAS.get(trait, "Descrição não disponível.")
            # Exemplo: "Visão no Escuro: Você enxerga na penumbra..."
            elements.append(Paragraph(f"<b>{trait}</b>: {desc}", styles['Normal']))
            elements.append(Spacer(1, 0.1*cm))
    else:
        elements.append(Paragraph("Nenhuma característica racial encontrada.", styles['Normal']))

    # --- Características de Classe ---
    class_name = character.class_name
    class_info = classes_data.get(class_name, {})
    elements.append(Spacer(1, 0.3*cm))
    elements.append(Paragraph(f"Classe: {class_name} (Nível {character.level})", styles['Heading2']))
    features_by_level = class_info.get('features', {})
    all_class_features = []
    for lvl in range(1, character.level+1):
        if lvl in features_by_level:
            all_class_features.extend(features_by_level[lvl])
    if character.subclass and character.level >= 3:
        all_class_features.append(f"Arquétipo: {character.subclass}")

    if all_class_features:
        for feat in all_class_features:
            # Se for "Arquétipo: ...", a descrição pode estar ligada diretamente ao nome da subclasse
            if feat.startswith("Arquétipo: "):
                subclass_name = feat[10:]  # remove "Arquétipo: "
                desc = DESCRICOES_CARACTERISTICAS.get(subclass_name, "Descrição não disponível.")
                elements.append(Paragraph(f"<b>{feat}</b>: {desc}", styles['Normal']))
            else:
                desc = DESCRICOES_CARACTERISTICAS.get(feat, "Descrição não disponível.")
                elements.append(Paragraph(f"<b>{feat}</b>: {desc}", styles['Normal']))
            elements.append(Spacer(1, 0.1*cm))
    else:
        elements.append(Paragraph("Nenhuma característica de classe encontrada.", styles['Normal']))


    # --- Magias (descrições completas) ---
    spells = character.spells.strip()
    elements.append(Spacer(1, 0.3*cm))
    elements.append(Paragraph("Magias", styles['Heading2']))
    if spells:
        spell_names = [s.strip() for s in spells.split('\n') if s.strip()]
        for spell_name in spell_names:
            spell_info = spells_data.get(spell_name)
            if spell_info:
                elements.append(Paragraph(f"<b>{spell_name}</b>", styles['Heading3']))
                nivel_text = f"Nível {spell_info['nivel']} (Truque)" if spell_info['nivel'] == 0 else f"Nível {spell_info['nivel']}"
                details = (
                    f"<b>{nivel_text}</b><br/>"
                    f"<b>Escola:</b> {spell_info['escola']}<br/>"
                    f"<b>Tempo de Conjuração:</b> {spell_info['conjuracao']}<br/>"
                    f"<b>Alcance:</b> {spell_info['alcance']}<br/>"
                    f"<b>Componentes:</b> {spell_info['componentes']}<br/>"
                    f"<b>Duração:</b> {spell_info['duracao']}<br/>"
                    f"<b>Descrição:</b> {spell_info['descricao']}"
                )
                elements.append(Paragraph(details, styles['Normal']))
                elements.append(Spacer(1, 0.2*cm))
            else:
                elements.append(Paragraph(f"<b>{spell_name}</b>: Descrição não encontrada.", styles['Normal']))
    else:
        elements.append(Paragraph("Nenhuma magia selecionada.", styles['Normal']))

    # Finaliza o PDF
    doc.build(elements)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf