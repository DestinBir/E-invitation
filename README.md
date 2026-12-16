# E-invitation — Personalised Invitation Generator

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.0-092E20?logo=django&logoColor=white)
![ReportLab](https://img.shields.io/badge/PDF-ReportLab-red)

Django app that generates **personalised PDF invitations** for an event: enter or import guests, and the app renders one invitation per guest
on the event template (ReportLab + svglib) and bundles them as a PDF.

## Routes

| Route | Purpose |
| --- | --- |
| `/` | Guest list and invitation form |
| `/generate_invitations_pdf/` | Generate the PDF invitations |
| `/admin/` | Manage guests (`Invitation` model) |

## Getting started

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

`InvitationConférence.docx` is the original invitation text used for the template.

---

Private project — all rights reserved.
