from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

doc = SimpleDocTemplate("reflection.pdf", pagesize=letter,
                         topMargin=1*inch, bottomMargin=1*inch,
                         leftMargin=1*inch, rightMargin=1*inch)
styles = getSampleStyleSheet()
title_style = ParagraphStyle('Title2', parent=styles['Title'], fontSize=16, spaceAfter=16)
heading_style = ParagraphStyle('H', parent=styles['Heading2'], fontSize=12, spaceBefore=12, spaceAfter=6)
body_style = ParagraphStyle('Body', parent=styles['Normal'], fontSize=11, leading=16)

story = []
story.append(Paragraph("Reflection: CSS Frameworks and Git in Web Development", title_style))

story.append(Paragraph("How do CSS frameworks improve front-end development?", heading_style))
story.append(Paragraph(
    "CSS frameworks like Tailwind and Bootstrap speed up front-end development by providing "
    "pre-built, tested styles and layout tools instead of requiring every rule to be written "
    "from scratch. Using Tailwind's utility classes in this project, I could build a responsive "
    "grid, spacing, colors, and hover effects directly in the HTML without writing a separate "
    "stylesheet. This reduces the chance of inconsistent styling across pages, makes responsive "
    "design easier since breakpoints (such as sm: and md:) are built in, and shortens development "
    "time because common patterns like navigation bars, grids, and buttons are already solved. "
    "Frameworks also make it easier for teams to stay consistent, since everyone is drawing from "
    "the same design system rather than inventing their own class names and values.",
    body_style
))

story.append(Paragraph("Why is Git essential in collaborative projects?", heading_style))
story.append(Paragraph(
    "Git is essential because it lets multiple people (or a single developer working on multiple "
    "features) change the same codebase without overwriting each other's work. In this project, "
    "creating a separate feature-style branch let me experiment with new styling without touching "
    "the working version on main. If something had gone wrong, I could simply discard the branch. "
    "Git also keeps a full history of every commit, so changes can be tracked, reviewed, and rolled "
    "back if needed. In real collaborative projects, this branching model allows several developers "
    "to work on different features at once, and merging brings that work back together safely, with "
    "conflicts surfaced explicitly rather than silently overwriting someone's changes. Without Git, "
    "coordinating changes across a team would be slow, error-prone, and difficult to track.",
    body_style
))

doc.build(story)
print("done")
