from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Invitation
from .forms import InvitationForm

import os
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle

from django.core.mail import EmailMessage
from django.contrib import messages


def send_email(subject, message, recipient_list, pdf_content):
    email = EmailMessage(subject, message, from_email='contact@codegrowthalive.com', to=recipient_list)
    email.attach('invitation.pdf', pdf_content, 'application/pdf')
    email.send()


def generate_invitation_pdf(invitation):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=72, rightMargin=72, topMargin=72, bottomMargin=72)

    # Custom styles for the text
    styles = getSampleStyleSheet()
    style_title = ParagraphStyle(name='Title', fontSize=14, leading=16, alignment=1, spaceAfter=12, textColor=colors.black)
    style_normal = styles['Normal']
    style_normal.fontSize = 12
    style_normal.leading = 14
    style_normal.spaceAfter = 10
    style_normal.textColor = colors.black

    content = []

    # Add header text with image
    header_text = (
        "<font size=16 color='#2C3E50'>INVITATION</font><br/><br/>"
        "<font size=12 color='#2C3E50'>"
        "UNIVERSITE CATHOLIQUE DE BUKAVU, UCB<br/>"
        "FACULTE DES SCIENCES<br/>"
        "Le Délégué Facultaire"
        "</font>"
    )
    header_paragraph = Paragraph(header_text, style_title)

    # Add image to header (replace 'static/img/logo.jpg' with your actual logo path)
    logo_path = 'static/img/logo.jpg'
    if os.path.exists(logo_path):
        logo = Image(logo_path, width=1*inch, height=1*inch)
        logo.hAlign = 'LEFT'
        logo.spaceBefore = 20  # Adjust spacing as needed
        logo.spaceAfter = 20   # Adjust spacing as needed
        header_content = [[logo, header_paragraph]]
        header_table = Table(header_content, colWidths=[1.5*inch, 5*inch])
        header_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ]))
        content.append(header_table)
    else:
        content.append(header_paragraph)

    content.append(Spacer(1, 0.2*inch))

    # Invitation text
    invitation_text = (
        f"<font size=12 color='#2C3E50'>Cher (e) {invitation.name},</font><br/><br/><br/><br/>"
        f"<font size=12 color='#2C3E50'>Nous avons l'honneur de vous convier, à la conférence organisée par la Faculté des Sciences de l'Université Catholique de Bukavu ce Vendredi 5 juillet 2024, de 8h30 à 13h, dans la grande salle de conférence de l'Hôtel New Riviera.<br/><br/><br/>"
        "Cet événement portera sur le thème principal \"L'intelligence Artificielle Au Service de la Détection des Risques Environnementaux\". Il réunira des experts, des décideurs et des acteurs clés autour de cette question d'importance stratégique pour notre région.<br/><br/><br/>"
        "Nous serions profondément honorés de vous accueillir et de vous présenter les réflexions et les travaux innovants qui seront menés durant cette conférence. Votre présence et votre précieuse contribution seraient une grande opportunité pour la faculté.<br/><br/><br/>"
        "Nous restons à votre entière disposition pour toute information complémentaire et vous prions d'agréer l'expression de notre haute considération."
        "</font>"
    )
    content.append(Paragraph(invitation_text, style_normal))

    # Build PDF
    doc.build(content)

    # Get PDF content from buffer
    pdf_content = buffer.getvalue()
    buffer.close()

    return pdf_content


def home(request):
    nombre = Invitation.objects.count()
    form = InvitationForm()

    if request.method == 'POST':
        form = InvitationForm(request.POST)
        if nombre >= 60:
            messages.warning(request, 'Le nombre maximum d\'invitations (60) a été atteint.')
        elif form.is_valid():
            invitation = form.save()
            pdf_content = generate_invitation_pdf(invitation)

            # Send email with attached PDF
            subject = "Invitation à la conférence scientifique"
            message = f"Bonjour {invitation.name},\n\nVeuillez trouver ci-joint l'invitation à la conférence scientifique."
            recipient_list = [invitation.email]
            send_email(subject, message, recipient_list, pdf_content)

            messages.success(request, f'Invitation pour {invitation.name} envoyée avec succès.')
            return redirect('home')
        else:
            messages.error(request, 'Il y a eu une erreur dans le formulaire. Veuillez réessayer.')

    context = {
        'nombre': 50-nombre,
        'form': form,
    }

    return render(request, 'home.html', context)

def generate_invitations_pdf(request):
    # Récupérer toutes les invitations enregistrées
    invitations = Invitation.objects.all()

    # Configuration du document PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="liste_invitations.pdf"'

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)

    # Contenu du PDF
    content = []

    styles = getSampleStyleSheet()
    style_title = styles['Title']
    style_body = styles['Normal']

    # En-tête du tableau
    table_data = [['Numéro', 'Nom', 'Email']]

    # Remplir les données du tableau avec les invitations
    for index, invitation in enumerate(invitations, start=1):
        table_data.append([index, invitation.name, invitation.email])

    # Création du tableau
    table = Table(table_data, repeatRows=1, hAlign='CENTER', colWidths=[50, 200, 200])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('INNERGRID', (0, 0), (-1, -1), 0.25, colors.black),
        ('BOX', (0, 0), (-1, -1), 0.25, colors.black),
    ]))

    # Ajouter le tableau au contenu du PDF
    content.append(Paragraph('Liste des Invitations Enregistrées', style_title))
    content.append(table)

    # Construire le PDF
    doc.build(content)
    pdf_content = buffer.getvalue()
    buffer.close()

    # Retourner la réponse HTTP avec le contenu du PDF
    response.write(pdf_content)
    return response