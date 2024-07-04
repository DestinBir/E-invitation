from django.shortcuts import render, redirect
from .models import Invitation
from .forms import InvitationForm

import os
from io import BytesIO
from reportlab.lib.pagesizes import A6
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.graphics import renderPDF
from svglib.svglib import svg2rlg
from django.core.mail import EmailMessage
from django.http import HttpResponse
from django.contrib import messages

def send_email(subject, message, recipient_list, pdf_content):
    email = EmailMessage(subject, message, from_email='contact@codegrowthalive.com', to=recipient_list)
    email.attach('invitation.pdf', pdf_content, 'application/pdf')
    email.send()

def generate_invitation_pdf(invitation):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A6)

    # Custom styles for the text
    styles = getSampleStyleSheet()
    style_title = ParagraphStyle(name='Title', fontSize=18, leading=22, alignment=1, spaceAfter=12, textColor=colors.HexColor('#2C3E50'))
    style_normal = styles['Normal']
    style_normal.fontSize = 10
    style_normal.leading = 12
    style_normal.spaceAfter = 10

    content = []

    # Add logo
    logo_path = 'static/img/logo.jpg'  # Ensure this path is correct
    if os.path.exists(logo_path):
        logo = Image(logo_path, width=1.5*inch, height=1*inch)
        logo.hAlign = 'CENTER'
        content.append(logo)

    # Add SVG design
    

    # Add invitation text
    invitation_text = (
        "UNIVERSITE CATHOLIQUE DE BUKAVU,  UCB A.S.B.L. "
        "FACULTE DES SCIENCES\n"
        "Le Délégué Facultaire\n\n\n\n\n\n"
        f"Nous avons l'honneur de vous convier, {invitation.name}, à la conférence organisée par la Faculté des Sciences de l'Université Catholique de Bukavu ce Vendredi 5 juillet 2024, de 8h30 à 13h, dans la grande salle de conférence de l'Hôtel New Riviera.\n\n"
        "Cet événement portera sur le thème principal \"L'intelligence Artificielle Au Service de la Détection des Risques Environnementaux\". Il réunira des experts, des décideurs et des acteurs clés autour de cette question d'importance stratégique pour notre région.\n\n"
        "Nous serions profondément honoré de vous accueillir et de vous présenter les réflexions et les travaux innovants qui seront menés durant cette conférence. Votre présence et votre précieuse contribution seraient une grande opportunité pour la faculté.\n\n"
        "Nous restons à votre entière disposition pour toute information complémentaire et vous prions d'agréer l'expression de notre haute considération."
    )

    content.append(Paragraph(invitation_text, style_normal))

    doc.build(content)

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
            
            # Send the email with the PDF attached
            subject = "Invitation à la conférence scientifique"
            message = f"Bonjour {invitation.name},\n\nVeuillez trouver ci-joint l'invitation à la conférence scientifique."
            recipient_list = [invitation.email]
            send_email(subject, message, recipient_list, pdf_content)
            
            messages.success(request, f'Invitation pour {invitation.name} envoyée avec succès.')
            return redirect('home')
        else:
            messages.error(request, 'Il y a eu une erreur dans le formulaire. Veuillez réessayer.')
    
    context = {
        'nombre': nombre,
        'form': form,
    }
    
    return render(request, 'home.html', context)
