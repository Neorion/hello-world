"""
Customer message scripts for the Tradie Paperwork Pack (Australia).

One list of messages, written out two ways:
  06-Customer-Message-Scripts.docx   to read and edit
  06-Customer-Message-Scripts.txt    plain text, easy to copy into SMS or email on a phone

Rules for the messages: plain Australian English, short, polite, no threats, no legal claims,
no interest or fee demands. Words in [square brackets] are for the buyer to replace.
"""

from docx.oxml import OxmlElement
from docx.shared import Cm, Pt

from make_docs import GREY, INK, TINT_HEX, min_height, new_document, shade, table, write

INTRO = [
    "Copy a message, replace the words in [square brackets], and send it by SMS or email. "
    "Change the wording to sound like you.",
    "Keep messages short and send them at reasonable hours. Put anything about price or a change "
    "to the job in writing, even after a phone call, so both of you can look back at it.",
]

GROUPS = [
    ("Before the job", [
        ("Reply to a new enquiry",
         "Send the same day if you can.",
         "Hi [name], thanks for getting in touch about [job]. I can come and have a look on [day] at "
         "[time]. Does that suit? If you can send a couple of photos first, that would help. [Your name], "
         "[business name]"),
        ("Confirm a site visit",
         "The day before you inspect the job.",
         "Hi [name], confirming I will be at [address] tomorrow at [time] to look at [job]. It should take "
         "about [20] minutes. Let me know if anything changes. [Your name]"),
        ("Quote sent",
         "When you email or hand over the quote.",
         "Hi [name], I have emailed your quote for [job]. The total is $[amount] [including GST]. It lists "
         "what is included and what is not, and it is valid until [date]. Happy to go through it over the "
         "phone if you have questions. [Your name]"),
        ("Quote follow-up",
         "Three or four days after the quote, if you have heard nothing.",
         "Hi [name], just checking the quote for [job] reached you. Let me know if you have any questions "
         "or would like anything changed. [Your name]"),
        ("Last follow-up on a quote",
         "About a week later. It lets you close the loop and plan your work.",
         "Hi [name], I am planning my work for the next few weeks. The quote for [job] is valid until "
         "[date]. If you would like to go ahead, let me know and I will book you in. If it is not right "
         "for you at the moment, no problem at all. [Your name]"),
        ("Quote accepted: deposit and booking",
         "When the customer says yes. Check your state's deposit limit before you set the amount.",
         "Thanks [name], glad to be doing the job. To book it in, please sign and return the quote. "
         "I will send an invoice for the deposit of $[amount]. Once that is paid I will confirm your "
         "start date, which looks like [date]. [Your name]"),
        ("Declining a job",
         "When the job is not one you can or want to take on.",
         "Hi [name], thanks for thinking of me for [job]. I am not able to take it on [at the moment / "
         "as it is outside the work I do], and I would rather tell you now than keep you waiting. I hope "
         "you find someone good for it. [Your name]"),
    ]),
    ("During the job", [
        ("Booking confirmation",
         "A day or two before you start.",
         "Hi [name], confirming we start [job] on [day] at [time]. We will need [access to the side gate / "
         "the driveway clear / power and water on]. The work should take about [number] days. See you then. "
         "[Your name]"),
        ("Running late",
         "As soon as you know. Earlier is better.",
         "Hi [name], I am running behind on the job before yours and will be there at about [time] "
         "instead of [time]. Sorry for the wait. If that does not suit, let me know and we will find "
         "another time. [Your name]"),
        ("Need to reschedule",
         "Weather, illness, a supplier delay or an earlier job running over.",
         "Hi [name], sorry, I need to move your job because of [the weather / a delay with materials]. "
         "The next day I can do is [day] at [time]. Does that suit? Apologies for the change. [Your name]"),
        ("Found a problem on site",
         "When you uncover something that was not in the quote. Stop that part of the work first.",
         "Hi [name], while working on [job] I found [problem]. I have sent you photos. I have stopped work "
         "on that part until we have talked. Can I call you in the next hour to go through the options? "
         "[Your name]"),
        ("Variation needs your approval",
         "After you have talked it through and filled in the variation form.",
         "Hi [name], as discussed, I have emailed a variation for [change]. It adds $[amount] [including "
         "GST] and about [time] to the job. If you are happy with it, please sign and send it back and "
         "I will go ahead. I will not start that part until I hear from "
         "you. [Your name]"),
        ("Progress update",
         "At the end of the day on a job that runs for several days.",
         "Hi [name], a quick update on [job]. Today we finished [work done]. Tomorrow we will be doing "
         "[next step], starting at [time]. We are on track to finish on [day]. [Your name]"),
    ]),
    ("Finishing and getting paid", [
        ("Job finished",
         "The day you finish.",
         "Hi [name], [job] is finished and the site is cleaned up. Please have a look when you can, and "
         "tell me if there is anything you are not happy with so I can sort it out. I will send the "
         "invoice [today / tomorrow]. Thanks for having us. [Your name]"),
        ("Invoice sent",
         "With the invoice, or straight after.",
         "Hi [name], I have emailed invoice [number] for [job]. The amount due is $[amount], payable by "
         "[date]. Bank details are on the invoice. Please use the invoice number as the reference. "
         "Thanks again. [Your name]"),
        ("Payment received",
         "When the money arrives.",
         "Hi [name], payment received for invoice [number], thank you. It was good working with you. "
         "If you need anything else done, you have my number. [Your name]"),
        ("Friendly reminder",
         "A day or two after the due date.",
         "Hi [name], a quick reminder that invoice [number] for $[amount] was due on [date]. It may have "
         "slipped through, so I have emailed it again. Let me know if you need the bank details or have "
         "any questions. Thanks, [Your name]"),
        ("Firmer overdue reminder",
         "About a week overdue, if the first reminder was not answered.",
         "Hi [name], invoice [number] for $[amount] is now [number] days overdue. Could you please pay it "
         "by [date], or call me today if there is a problem with the work or the invoice. I would like "
         "to get it sorted. [Your name], [phone]"),
        ("Offer of a payment plan",
         "When the customer says they cannot pay it all at once.",
         "Hi [name], thanks for letting me know. I can split invoice [number] into [number] payments of "
         "$[amount], due on [dates]. If that works for you, please reply to confirm and make the first "
         "payment by [date]. [Your name]"),
        ("Final reminder",
         "Two weeks or more overdue, after a phone call has not worked.",
         "Hi [name], invoice [number] for $[amount] was due on [date] and is still unpaid. I have tried "
         "to reach you on [dates]. Please pay the amount, or call me to agree on a plan, by [date]. "
         "I would much rather sort this out between us. If I have not heard from you by then, I will get "
         "advice on what to do next. [Your name], [phone]"),
    ]),
    ("After the job", [
        ("Asking for a review",
         "A few days after a job that went well and has been paid.",
         "Hi [name], I hope you are happy with [job]. If you have two minutes, an honest review on "
         "[where] would help my business a lot. Here is the link: [link]. No pressure, and thanks again. "
         "[Your name]"),
        ("Replying to a complaint",
         "As soon as you hear there is a problem. Then go and look at it.",
         "Hi [name], thanks for telling me, and sorry you are not happy with [issue]. I would like to "
         "come and look at it myself. Can I come by on [day] at [time]? Once I have seen it, we can "
         "agree on what happens next. [Your name]"),
    ]),
]

MESSAGE_COUNT = sum(len(items) for _, items in GROUPS)


def build_docx(path):
    doc = new_document()
    section = doc.sections[0]
    section.top_margin, section.bottom_margin = Cm(1.8), Cm(1.8)

    def para(text, size=10, bold=False, italic=False, colour=None, before=0, after=4, keep=False):
        par = doc.add_paragraph()
        par.paragraph_format.space_before, par.paragraph_format.space_after = Pt(before), Pt(after)
        par.paragraph_format.keep_with_next = keep
        run = par.add_run(text)
        run.bold, run.italic = bold, italic
        run.font.size = Pt(size)
        if colour is not None:
            run.font.color.rgb = colour
        return par

    para("Customer message scripts", size=20, bold=True, colour=INK, after=6)
    para(f"{MESSAGE_COUNT} short messages for SMS and email", size=11, colour=GREY, after=8)
    for line in INTRO:
        para(line, after=5)
    number = 0
    for group, items in GROUPS:
        para(group, size=13, bold=True, colour=INK, before=12, after=6, keep=True)
        for title, when, text in items:
            number += 1
            para(f"{number}. {title}", size=10.5, bold=True, before=6, after=1, keep=True)
            para(f"When: {when}", size=9, italic=True, colour=GREY, after=3, keep=True)
            tbl = table(doc, [17.0], 1)
            cell = tbl.cell(0, 0)
            shade(cell, TINT_HEX)
            write(cell, text, size=10)
            # Keep a message in one piece: do not let its row break across pages
            tbl.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    doc.save(path)


def build_txt(path):
    lines = ["CUSTOMER MESSAGE SCRIPTS", f"{MESSAGE_COUNT} short messages for SMS and email", ""]
    lines += INTRO + [""]
    number = 0
    for group, items in GROUPS:
        lines += ["=" * 60, group.upper(), "=" * 60, ""]
        for title, when, text in items:
            number += 1
            lines += [f"{number}. {title}", f"When: {when}", "", text, "", ""]
    # Windows line endings so the file reads properly in Notepad as well
    path.write_text("\r\n".join(lines), encoding="utf-8", newline="")
