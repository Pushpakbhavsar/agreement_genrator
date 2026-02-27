from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors

import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_font_path(filename):
    return os.path.join(BASE_DIR, filename)

# ================= FONT REGISTRATION =================
pdfmetrics.registerFont(TTFont("TimesNewRoman", get_font_path("times.ttf")))
pdfmetrics.registerFont(TTFont("TimesNewRoman-Bold", get_font_path("timesbd.ttf")))
pdfmetrics.registerFont(TTFont("TimesNewRoman-Italic", get_font_path("timesi.ttf")))
pdfmetrics.registerFont(TTFont("TimesNewRoman-BoldItalic", get_font_path("timesbi.ttf")))

pdfmetrics.registerFontFamily(
    "TimesNewRoman",
    normal="TimesNewRoman",
    bold="TimesNewRoman-Bold",
    italic="TimesNewRoman-Italic",
    boldItalic="TimesNewRoman-BoldItalic",
)

# ================= HEADER =================
def draw_contract_header(c, width, height):
    logo_path = os.path.join(BASE_DIR, "logo.png")
    left_margin = 40
    top_margin = 40
    header_top_y = height - top_margin

    if os.path.exists(logo_path):
        img = ImageReader(logo_path)
        img_width, img_height = img.getSize()
        desired_width = 140
        aspect = img_height / img_width
        desired_height = desired_width * aspect
        logo_y = header_top_y - desired_height
        c.drawImage(img, left_margin, logo_y, width=desired_width, height=desired_height, mask='auto')

    c.setFont("TimesNewRoman-Bold", 20)
    c.drawCentredString(width / 2, header_top_y - 35, "        Clear Debtway Private Limited.")
    c.setStrokeColorRGB(0/255, 102/255, 204/255)
    c.setLineWidth(0.3)
    c.line(40, height - 115, width - 40, height - 115)


# ================= MAIN PDF =================
def client_contract_pdf(notice_date, customer_name, address,
                        email, PAN, Date_of_Birth, phone, start_date,
                        ann_d_exe_date, ann_e_exe_date, ann_f_exe_date,
                        loan_rows=None):

    if loan_rows is None:
        loan_rows = []

    output_dir = os.path.join(BASE_DIR, "output")
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, f"contract_{customer_name.replace(' ', '_')}.pdf")

    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    draw_contract_header(c, width, height)

    c.setFont("TimesNewRoman-Bold", 14)
    c.drawCentredString(width/2, height - 135, "Agreement")

    def get_ordinal(n):
        if 11 <= n % 100 <= 13:
            return f"{n}th"
        return f"{n}{ {1:'st', 2:'nd', 3:'rd'}.get(n % 10, 'th') }"

    text_y = height - 170
    day_ordinal = get_ordinal(notice_date.day)
    month = notice_date.strftime("%B")
    year = notice_date.strftime("%Y")

    paragraph = (
        "This Consultancy agreement, hereinafter referred as 'The Agreement', "
        f"is made on this {day_ordinal} day of {month}\n{year}."
    )

    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.setLeading(14)
    for line in paragraph.split("\n"):
        text.textLine(line)
    c.drawText(text)

    text_y -= 30
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.setLeading(14)
    text.textLine("M/s. Clear DebtWay Private Limited., having its operations/customer service office at Office No.141,")
    text.textLine("1st floor, B Wing, Jay Ganesh Vision,Akurdi, Pune, India on the first part, hereinafter referred as the")
    text.setFont("TimesNewRoman-Bold", 12)
    text.textOut("FIRST PARTY")
    text.setFont("TimesNewRoman", 12)
    text.textLine(", which includes his/her successors in this office.")
    text.setFont("TimesNewRoman-Bold", 12)
    text.textLine("")
    text.textLine("And")
    c.drawText(text)

    text_y -= 78
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.setLeading(14)
    text.textLine(f"{customer_name}")
    text.textLine(f"{address}")
    text.textLine(f"{email}")
    c.drawText(text)
    text_y -= 45

    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.textOut("hereinafter referred as the ")
    text.setFont("TimesNewRoman-Bold", 12)
    text.textOut("SECOND PARTY")
    text.setFont("TimesNewRoman", 12)
    text.textLine(" or the Client.")
    c.drawText(text)

    text_y -= 25
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.textLine('And the first party and the second party together hereinafter referred as \u201cthe parties\u201d')
    c.drawText(text)
    text_y -= 25

    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman-Bold", 12)
    text.textOut("WHEREAS ")
    text.setFont("TimesNewRoman", 12)
    text.textLine("the first party is involved in advising individuals in the matters of loan negotiation and")
    text.textLine(" settlement of unsecured loans")
    c.drawText(text)
    text_y -= 45

    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman-Bold", 12)
    text.textOut("WHEREAS ")
    text.setFont("TimesNewRoman", 12)
    text.textLine("the second party has indicated an inability to service the monthly loan installments and is")
    text.textLine("desirous of getting the loans negotiated and accordingly wishes to get consultation for the same from the ")
    text.textLine("first party.")
    c.drawText(text)
    text_y -= 45

    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman-Bold", 12)
    text.textOut("WHEREAS ")
    text.setFont("TimesNewRoman", 12)
    text.textLine("the first party agrees to provide consultancy service to the second party on some")
    text.textLine("terms and Conditions.")
    c.drawText(text)
    text_y -= 45

    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman-Bold", 12)
    text.textOut("WHEREAS ")
    text.setFont("TimesNewRoman", 12)
    text.textLine("both the parties want to write it down the various terms and conditions agreed upon them.")
    c.drawText(text)
    text_y -= 45

    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.textLine("NOW THIS AGREEMENT WITNESETH AS FOLLOWS:-")
    text.textLine("1. The client has sought consulting assistance from the first party with respect to negotiation of")
    text.textLine("outstanding unsecured loans with the creditors of the second party. The first party has agreed to provide")
    text.textLine("consultancy services with respect to the loan negotiations & settlement with the creditors of the second")
    text.textLine("party. The second party authorizes the first party to communicate with creditors. The first party will ")
    text.textLine("undertake to communicate with only those creditors listed in Annexure A. The second party may have ")
    text.textLine("other creditors than those listed in Annexure A but such creditors would deemed to be out of scope for ")
    text.textLine("the purpose of this agreement.")
    text.textLine("")
    text.textLine("2. The first party has agreed to provide consultancy to the second party based on")
    text.textLine("significant expertise and skills in the area of financial negotiations and debt resolution, which are")
    text.textLine("valuable to the second party in view of their financial difficulties and inability to fulfill their loan")
    text.textLine("obligation.")
    text.textLine("")
    c.drawText(text)

    c.showPage()
    text_y = height - 100
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.textLine("3. First Party Obligations")
    text.textLine("a. The first party has developed a detailed process and methodology for its clients to reduce their ")
    text.textLine("debt burden through debt settlement achieved via financial discipline and negotiation with their ")
    text.textLine("lenders and accordingly, as part of the consultancy service, would provide the second party a ")
    text.textLine("financial mechanism to accumulate necessary savings in order to initiate negotiations with the")
    text.textLine("")
    text.textLine("b. The first party will provide recommendations to second party regarding potential settlement")
    text.textLine("options based on the discussions and negotiations with the relevant creditors.")
    text.textLine("")
    text.textLine("c. The first party will provide second party with relevant information, guidance and training ")
    text.textLine("regarding their rights as bestowed onto them by the government and other important ")
    text.textLine("regulatory institutions.")
    text.textLine("")
    text.textLine("d. The first party will provide the second party with draft paperwork, vetted by its legal panel, ")
    text.textLine("which the second party can utilize for communicating with relevant creditors and their ")
    text.textLine("representatives including collection agencies.")
    text.textLine("")
    text.textLine("e. The first party will assist the second party in reviewing all the data and evidence necessary to")
    text.textLine("communicate with the relevant creditors and if required take support from government and ")
    text.textLine("regulatory institutions to stop any harassment and provide ready documents for any litigation at ")
    text.textLine("a future date.")
    text.textLine("")
    text.textLine("f. As per RBI guidelines and Supreme Court judgments, banks only have legal recourse and in no ")
    text.textLine("circumstances can use coercive measures for recovery. In spite of the laid down rules, if the")
    text.textLine("second party faces any harassment, the first party will immediately take necessary steps to lodge")
    text.textLine("complaints with bank nodal officer / ombudsmen, RBI and enforcement agencies. The first party")
    text.textLine("will also use this evidence to negotiate and settle better terms with the relevant creditor(s).")
    text.textLine("")
    text.textLine("g. The first party would enter into negotiations with creditors on behalf of the second party ")
    text.textLine("from the funds in the second party's client account as mentioned in Annexure C. In case of ")
    text.textLine("multiple creditors, the negotiation would happen on situational basis.")
    text.textLine("")
    text.textLine("h. The first party would inform the second party by email, any communication it receives from ")
    text.textLine("the creditors including settlement offers if any.")
    text.textLine("")
    text.textLine("i. The first party will monitor the financial mechanism established under this agreement to ")
    text.textLine("ensure financial discipline and adherence to the savings plan set forth in the agreement in ")
    text.textLine("Annexure C.")
    text.textLine("")
    text.textLine("j. The first party relies on a panel of lawyers for any litigation support required by its clients.The")
    text.textLine("current agreement includes legal representation in lok adalat/arbitration/Legal notices. In case ")
    text.textLine("required, the first party would provide the second party options in terms of available lawyers")
    text.textLine("from its panel. The second party would be free to engage one of the lawyers presented by the ")
    text.textLine("first party or take any outside legal assistance for any litigation or legal representation.")
    text.textLine("")
    text.textLine("k. The first party will inform the second party by e-mail and SMS of the agreed dates for ")
    text.textLine("transfer of funds for purpose of saving for settlement to the second party's loan settlement ")
    text.textLine("account. The first party would inform dates five days in advance so as to give enough time to ")
    text.textLine("the second party to arrange the necessary funds.")
    c.drawText(text)

    c.showPage()
    text_y = height - 100
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.textLine("4.Client Obligations")
    text.textLine("a. The second party understands that the first party has agreed to consult and assist the client ")
    text.textLine("only because the client is in financial difficulty to service their loan obligation and does not ")
    text.textLine("have the expertise to go through the process of negotiation and settlement of their loans")
    text.textLine("themselves.")
    text.textLine("")
    text.textLine("b. The second party agrees to consider the recommendations of the first party regarding any ")
    text.textLine("potential settlements.")
    text.textLine("")
    text.textLine("c. The second party agrees to pay the monthly fees of the first party each month as per ")
    text.textLine('prescribed dates (referred to as \u201cdebit 2 date\u201d) in Annexure C, in order for the first party to ')
    text.textLine("provide uninterrupted consulting services.")
    text.textLine("")
    text.textLine("d. Both parties will deal in a professional manner during the tenure of the agreement and will ")
    text.textLine("escalate any issue as prescribed in the agreement.")
    text.textLine("")
    text.textLine("e. The second party authorizes the first party to disclose to any of the creditors any information")
    text.textLine("concerning the client's financial condition and status including, but not limited to, income, ")
    text.textLine("debts, credits, and location information; and obtain necessary financial information concerning ")
    text.textLine("Client from any of the creditors.")
    text.textLine("")
    text.textLine("f. The second party agrees to take any communication from the first party regarding failure of ")
    text.textLine("funds transfer for the purpose of saving to loan settlement account as urgent and important and ")
    text.textLine("make necessary arrangements for funds in order to complete the funds transfer within one ")
    text.textLine("working day.")
    text.textLine("")
    text.textLine("g. The second party shall disclose to the first party any pending court cases or any litigation at ")
    text.textLine("the earliest. The second party agrees to immediately alert the first party in the event of a major ")
    text.textLine("change in the financial status such as job loss, undertaking of any new loan, starting a business, ")
    text.textLine("sale of asset, etc. The second party also agrees to inform the first party in case of any address")
    text.textLine("change, phone number change, etc.")
    text.textLine("")
    text.textLine("h. The second party agrees to forward all important online and written communication it has ")
    text.textLine("received from creditors. The client agrees that future communication including and not limited ")
    text.textLine("to telephone calls and meetings with the creditors and any online and written communication ")
    text.textLine("would also be shared with the first party.")
    text.textLine("")
    text.textLine("i. The second party understands that the creditors could approach either party with a settlement ")
    text.textLine("offer during the tenure of the agreement. In the event that the creditors approach the second ")
    text.textLine("party with a settlement, the second party will provide necessary information to the first party in ")
    text.textLine("writing within 2 working days of receiving the settlement offer.")
    text.textLine("")
    c.drawText(text)

    c.showPage()
    text_y = height - 100
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.textLine("5.Client understands and agrees that")
    text.textLine("a. This agreement constitutes the entire agreement between the parties, and overrides any and all ")
    text.textLine("prior written or oral agreements between the two parties.")
    text.textLine("")
    text.textLine("b. The second party understands that given the current financial difficulties, taking any fresh ")
    text.textLine("loans will only push the client into a deeper debt-trap with serious consequences including ")
    text.textLine("drop in credit scores etc.")
    text.textLine("c. The second party understands that in case of credit cards if minimum amount due or MAD is ")
    text.textLine("paid, the lender(s) will apply annual interest charges in the range of 40 to 45 percent. The ")
    text.textLine("principal amount reductions will hence be marginal given the high interest charges and other ")
    text.textLine("charges. This leads the second party into a debt trap and also leads to a drop in their credit score. ")
    text.textLine("The second party also understands that in case of personal loans there is no provision of MAD.")
    text.textLine("")
    text.textLine("d. Negotiation with the creditors is a dynamic process and if the second party follows financial ")
    text.textLine("discipline and the procedures outlined in this agreement then a settlement can be reached ")
    text.textLine("though the actual settlement timelines may vary from those presented.")
    text.textLine("")
    text.textLine("e. Second party understands that the first party will initiate negotiations with the creditors of the ")
    text.textLine("second party from funds that have accrued in the client account as mentioned in Annexure C.")
    text.textLine("f.  Negotiation with creditors will continue even in the event that a law suit is filed by the ")
    text.textLine("creditors.")
    text.textLine("")
    text.textLine("g. The outcome of the loan negotiation process will depend on several factors including and not ")
    text.textLine("limited to client income, family income, relevant assets, timelines, creditor policies etc.")
    text.textLine("h. The second party will open a new account or assign an existing account for the purpose of ")
    text.textLine("saving for loan settlement and will be in complete control of the loan settlement account and ")
    text.textLine("operate the account on a day to day basis. The second party will make payments only to the ")
    text.textLine("first party and the lender(s) through this settlement account.")
    text.textLine("")
    text.textLine("i. The collection activities including call follow ups of the lender(s) will continue during the ")
    text.textLine("negotiation process. The first party will provide voice mail services to manage call follow ups.")
    text.textLine("WhatsApp calls from lender(s) need not be picked up.")
    text.textLine("")
    text.textLine("j. We have different associates to handle different buckets (same as before). In addition, if your ")
    text.textLine("associate doesn't change every 3 months please raise a ticket and escalate the matter since it's ")
    text.textLine("important that you have the relevant subject matter expert advice you as you move from one ")
    text.textLine("bucket to the next in the settlement process.")
    text.textLine("")
    text.textLine("k. Not all debts are eligible for loan settlement. Second Party should consider loan settlement ")
    text.textLine("only if they are in financial distress and unable to pay their loan EMIs.")
    text.textLine("")
    text.textLine("l. Loan settlement is the discretion of the lenders and only they can issue the settlement letters.")
    text.textLine("Second party understands that the first party can provide assistance and does not have any ")
    text.textLine("authority to issue such letters.")
    text.textLine("")
    text.textLine("m. The second party understands that any future loan is the sole discretion of the lender(s) and ")
    text.textLine("that credit scores are indicators that are published by third party agencies and not by the ")
    text.textLine("lender(s).")
    c.drawText(text)

    c.showPage()
    text_y = height - 100
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.textLine(" 6.Tenure - The first party expects to amicably close the matter with the lender(s) in 6 months. Both")
    text.textLine("parties can mutually agree for any extension/ renewal of the agreement on expiry of the current")
    text.textLine("agreement. In the event of an extension, both parties agree to sign a new agreement.")
    text.textLine("")
    text.textLine("7.Communication: - Both parties agree that given the sensitivity of the matter, the mode of ")
    text.textLine("communication between the two parties will be in writing, between the operations and customer service ")
    text.textLine("office of the first party at the email id or address mentioned in the agreement and the email id or address ")
    text.textLine("mentioned above of the second party. It is made clear by the first party to the second party that the local ")
    text.textLine("offices of the first party, if any, are not involved in the service delivery. Both parties are liable to")
    text.textLine("intimate the other party in case of change of address if any.")
    text.textLine("")
    text.textLine("8.Initial Fee & Monthly Fee \u2212 The second party agrees to pay the first party initial fee of Rs. 5,000/-")
    text.textLine("towards initiating the process. The monthly fees payable to the first party are listed in Annexure C and ")
    text.textLine("are for its continued monthly services and are nonrefundable. GST and applicable taxes will be charged ")
    text.textLine("as applicable.")
    text.textLine("")
    text.textLine("9.Voice Mail Service \u2212 The second party agrees to pay a monthly fee for voice mail services. In ")
    text.textLine("case monthly fees is delayed voice mail services will stop. In case client renews, client will receive a")
    text.textLine("new telephone number from the first party.")
    text.textLine("")
    text.textLine("10.Early Settlement \u2212 Lenders are expected to send settlement letters early in the process. In case of ")
    text.textLine("small outstanding amounts, letters can be expected by the third month or so. For larger outstandings, ")
    text.textLine("letters can come in 4 to 6 months. Some lenders will correspond faster than others. Second party has the ")
    text.textLine("right to accept or reject offers made by the lender in consultation with the first party. The agreement can ")
    text.textLine("be closed earlier in case of an early settlement with the creditors. The second party agrees that the first ")
    text.textLine("party will be entitled to its full fees as per Annexure C in case of an early settlement as it is a preferred ")
    text.textLine("outcome for the second party. If all accounts are settled before the expiry of the agreement, then the fees ")
    text.textLine("for the remaining duration as per Annexure C is not payable.")
    text.textLine("")
    text.textLine("11.Delayed Payments \u2212 The second party understands and confirms that if any monthly transfer of ")
    text.textLine("funds to the loan settlement account is not made on time, service delivery from the first party could be ")
    text.textLine("impacted. In case of repeated but short delays of upto two days, the first party will escalate the matter to ")
    text.textLine("the second party. In case the second party does not correct the situation and the funds transfers continue ")
    text.textLine("to be delayed, the first party has the right to levy additional service charges for excessive follow-up for ")
    text.textLine("up to ten percent of the monthly fee. In the event that there are lengthy delays of more than seven days, ")
    text.textLine("the first party has the right to terminate the agreement.")
    text.textLine("")
    text.textLine("12.ESCALATION:-In case the second party has any grievance at any time during the period of the ")
    text.textLine("agreement, the same can be escalated by sending an email as per the following step by step procedure:")
    text.textLine("Level 1: nodal.officer@clearurdebt.com")
    text.textLine("Level 2: escalation.mail@clearurdebt.com")
    text.textLine("Level 3: info@clearurdebt.com")
    text.textLine("The second party must first write to level 1 escalation email address and only escalate further step by step ")
    text.textLine("if not satisfied with the resolution provided at the previous step. Any escalation not following the ")
    text.textLine("prescribed procedure will be handled by the escalation team or transferred to legal team of the first party")
    text.textLine(" for appropriate response and resolution.")
    text.textLine("")
    text.textLine("The first party can also escalate to the second party in case of delayed transfer of funds to the loan ")
    text.textLine("settlement account or in case the second party fails to meet any of its other obligations.")
    c.drawText(text)

    c.showPage()
    text_y = height - 100
    line_height = 14
    all_lines = [
        " 13.Termination - Either party may cancel the agreement at any time, by giving written notice and citing",
        " reason for the termination. The first party may terminate the agreement in case the second party does",
        " not fulfil its client obligations as described in this agreement. The second party agrees that fees ",
        " paid to the first party up to that date is not refundable since the first party has provided consultancy",
        " services for that time period.",
        "",
        " 14.Chargeback: - The second party agrees that there is no provision for chargeback of first party fees",
        " in case the first party fees under this agreement has been paid through a credit card.",
        "",
        " 15.WARRANTY: - In any circumstances, the liability of the first party is limited to the fees paid by ",
        " the second party to the first party as per the agreement.",
        "",
        " 16.INDEMNIFICATION:\u2212 The second party agrees to indemnify the first party against any losses, claims ",
        " and/or damages that the first party may be subjected to due to non-compliance of loan repayment or ",
        " settlement by the second party.",
        "",
        " 17.FORCE MAJEURE: - In the event of the Force Majeure, neither party shall be considered in default",
        " in the performance of their contractual obligations under the Agreement. Events of force Majeure ",
        " include act of God, earthquake, fire, explosions, plague or epidemics, or as a consequence or restriction ",
        " by law or regulation of any government. In case of force Majeure the affected party shall promptly notify",
        " the other party in writing and furnish all relevant information thereto within one month of occurrence ",
        " of the event of Force Majeure.",
        "",
        " 18.CONFIDENTIALITY: - The first party is bound to keep the confidentiality of the particulars/ ",
        " information of the second party and the second party is bound to keep the confidentiality of the ",
        " materials/ information/ know-how connected with training and consultancy provided by the first party.",
        "",
        " 19.JURISDICTION/LEGAL: - The courts in Delhi shall have exclusive jurisdiction on any issues arising  ",
        " out of or connected with the present agreement. In case of disputes if any, the aggrieved party shall",
        " follow the escalation mechanism prescribed in the agreement and if not satisfied with the redressal",
        " provided through the escalation mechanism, serve notice to the opposite party addressing the grievances",
        " before initiating any legal actions/complaints, and the opposite party is bound to redress the grievances  ",
        " or in the alternative to give satisfactory reply within 30 days of the receipt of the notice and if not ",
        " satisfied by the reply, the aggrieved party can approach the courts of law in Delhi or Delhi International",
        " Arbitration Centre for the appointment of an arbitrator under the Arbitration and Conciliation Act in its",
        " amended forms and the decision of the Arbitrator shall be final.",
        "",
        " 20.Both the parties signing this agreement are competent to enter into the present agreement, read and ",
        " understood the various clauses stated above, and is signing below after understanding the same in its correct ",
        " perspective.",
    ]
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.setLeading(line_height)
    for line in all_lines:
        text.textLine(line)
    c.drawText(text)

    # ---- Signature Boxes on SAME page ----
    text_end_y = text_y - (len(all_lines) * line_height)

    # Separator line
    c.setStrokeColorRGB(0.7, 0.7, 0.7)
    c.setLineWidth(0.3)
    c.line(50, text_end_y - 10, width - 50, text_end_y - 10)

    left_x  = 50
    right_x = width / 2 + 20
    box_w   = 190
    box_h   = 35   # compact box
    cur_y   = text_end_y - 22

    # Party headers
    c.setFont("TimesNewRoman-Bold", 11)
    c.drawString(left_x,  cur_y, "FIRST PARTY")
    c.drawString(right_x, cur_y, "SECOND PARTY")

    cur_y -= 13
    c.setFont("TimesNewRoman", 10)
    c.drawString(left_x,  cur_y, "Clear DebtWay Private Limited.")
    c.drawString(right_x, cur_y, f"{customer_name}")

    cur_y -= 5
    # Boxes
    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(0.5)
    c.rect(left_x,  cur_y - box_h, box_w, box_h)
    c.rect(right_x, cur_y - box_h, box_w, box_h)

    c.setFont("TimesNewRoman", 8)
    c.setFillColorRGB(0.6, 0.6, 0.6)
    c.drawString(left_x  + 4, cur_y - 11, "Authorized Signature")
    c.drawString(right_x + 4, cur_y - 11, "Customer Signature")
    c.setFillColorRGB(0, 0, 0)

    cur_y -= (box_h + 12)
    c.setFont("TimesNewRoman", 9)
    c.drawString(left_x,  cur_y, "Date: _____________________")
    c.drawString(right_x, cur_y, "Date: _____________________")

    # ================= ANNEXURE A =================
    c.showPage()
    left_margin = 50
    current_y = height - 80

    c.setFont("TimesNewRoman-Bold", 14)
    c.drawCentredString(width / 2, current_y, "Annexure A \u2013 Client & Creditor Information")
    current_y -= 40

    formatted_dob = Date_of_Birth.strftime("%d-%m-%Y")
    formatted_start = start_date.strftime("%d-%m-%Y")

    client_data = [
        ["Items", "Details"],
        ["Name", customer_name],
        ["PAN Number", PAN],
        ["Date Of Birth", formatted_dob],
        ["Phone Number", phone],
        ["E-mail", email],
        ["Start Date", formatted_start],
    ]

    table1 = Table(client_data, colWidths=[150, 300], rowHeights=30)
    table1.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a3c2e")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (0, -1), colors.whitesmoke),
        ("FONTNAME", (0, 0), (-1, 0), "TimesNewRoman-Bold"),
        ("FONTNAME", (0, 1), (0, -1), "TimesNewRoman-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("ALIGN", (0, 1), (0, -1), "LEFT"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))

    w1, h1 = table1.wrap(0, 0)
    table1.drawOn(c, left_margin, current_y - h1)
    current_y -= (h1 + 30)

    total_amount = sum(int(row[2]) for row in loan_rows) if loan_rows else 0
    loan_data = [["Bank Name", "Loan Type (PL/CC)", "Loan Amount (Balance)"]] + loan_rows + [["Total", "", f"Rs. {total_amount:,}"]]

    loan_table = Table(loan_data, colWidths=[180, 180, 180], repeatRows=1)
    loan_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a3c2e")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#eef7f1")),
        ("FONTNAME", (0, 0), (-1, 0), "TimesNewRoman-Bold"),
        ("FONTNAME", (0, -1), (-1, -1), "TimesNewRoman-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))

    available_width = width - 2 * left_margin
    available_height = current_y
    split_tables = loan_table.split(available_width, available_height)

    for i, part in enumerate(split_tables):
        w, h = part.wrapOn(c, available_width, available_height)
        part.drawOn(c, left_margin, current_y - h)
        current_y -= (h + 20)
        if i < len(split_tables) - 1:
            c.showPage()
            current_y = height - 80

    # ================= ANNEXURE B =================
    c.showPage()
    left_margin = 50
    current_y = height - 80

    c.setFont("TimesNewRoman-Bold", 14)
    c.drawCentredString(width / 2, current_y, "Annexure B \u2013 Minimum Amount Due Calculations")
    current_y -= 40

    c.setFont("TimesNewRoman", 11)
    c.drawString(left_margin, current_y,
        "The table below illustrates how minimum amount due (MAD) payments lead to a debt trap for credit cards.")
    current_y -= 20
    c.drawString(left_margin, current_y,
        "Annual interest rate assumed: 42% p.a. (3.5% per month)")
    current_y -= 30

    mad_header = ["Month", "Opening Balance (Rs.)", "EMI / MAD Paid (Rs.)", "Interest (Rs.)", "Principal Reduced (Rs.)", "Closing Balance (Rs.)"]
    mad_data = [mad_header]
    for m in range(1, 13):
        mad_data.append([str(m), "", "", "", "", ""])

    mad_table = Table(mad_data, colWidths=[45, 90, 90, 80, 100, 90], repeatRows=1)
    mad_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a3c2e")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "TimesNewRoman-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 9),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f9f6")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("ROWHEIGHT", (0, 0), (-1, -1), 22),
    ]))

    w_b, h_b = mad_table.wrap(0, 0)
    mad_table.drawOn(c, left_margin, current_y - h_b)
    current_y -= (h_b + 20)

    c.setFont("TimesNewRoman-Italic", 10)
    c.drawString(left_margin, current_y,
        "* This table is for illustrative purposes. Actual values depend on the outstanding amount and lender's interest rate.")

    # ================= ANNEXURE C =================
    c.showPage()
    current_y = height - 80

    c.setFont("TimesNewRoman-Bold", 14)
    c.drawCentredString(width / 2, current_y, "Annexure C \u2013 Targeted Plan")
    current_y -= 35

    # Summary info block
    summary_data = [
        ["Client Name", customer_name],
        ["Total Loan", f"Rs. {total_amount:,}"],
        ["Agreement Duration", "6 Months"],
        ["Legal Consultancy Fees", "As per schedule below"],
        ["Settlement Range*", "Typically 40% \u2013 60% of outstanding"],
        ["Settlement Duration**", "4 \u2013 6 months (varies per lender)"],
    ]
    summary_table = Table(summary_data, colWidths=[180, 310])
    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#eef7f1")),
        ("FONTNAME", (0, 0), (0, -1), "TimesNewRoman-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "TimesNewRoman"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWHEIGHT", (0, 0), (-1, -1), 24),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ]))
    w_s, h_s = summary_table.wrap(0, 0)
    summary_table.drawOn(c, left_margin, current_y - h_s)
    current_y -= (h_s + 10)

    c.setFont("TimesNewRoman-Italic", 9)
    c.drawString(left_margin, current_y, "*This is based on past precedents. Each case is unique and at the discretion of the lenders.")
    current_y -= 14
    c.drawString(left_margin, current_y, "**To get faster settlement, save as much as possible on a monthly basis.")
    current_y -= 30

    c.setFont("TimesNewRoman-Bold", 12)
    c.drawString(left_margin, current_y, "Legal Consultancy Schedule")
    current_y -= 20

    consult_data = [
        ["Month", "Legal Fees (Rs.)", "Due Date"],
        ["1", "", ""],
        ["2", "", ""],
        ["3", "", ""],
        ["4", "", ""],
        ["5", "", ""],
        ["6", "", ""],
    ]
    consult_table = Table(consult_data, colWidths=[80, 160, 250], repeatRows=1)
    consult_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a3c2e")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "TimesNewRoman-Bold"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f9f6")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWHEIGHT", (0, 0), (-1, -1), 26),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    w_c, h_c = consult_table.wrap(0, 0)
    consult_table.drawOn(c, left_margin, current_y - h_c)

    # ================= ANNEXURE D =================
    c.showPage()
    text_y = height - 100
    lh = 14  # line height
    c.setFont("TimesNewRoman-Bold", 14)
    c.drawCentredString(width/2, height - 70, "Annexure D \u2013 Confirmation of First Contact")
    ann_d_lines = [
        f"I, {customer_name} expressly confirm that I have not received any financial proposal from M/s. Clear",
        "DebtWay Private Limited. Prior to the date of this agreement for the purpose of loan settlement / loan",
        "restructuring. I understand that the first party provides settlements assurance policy only in select cases",
        "after careful examination of the case.",
        "",
        "I understand that I may not be entitled to such an assurance policy if I have contracted the company in",
        "the past since with passage of time my case may have weakened and it may not be possible for the first",
        "party to give me the assurances which were provided earlier. In case I have contacted the first party",
        "earlier with a different name, contact number, e-mail etc. the first party is entitled to:",
        "\u2022  Withdraw the settlement assurance (if any has been provided)",
        "",
    ]
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.setLeading(lh)
    for line in ann_d_lines:
        text.textLine(line)
    c.drawText(text)
    after_d = text_y - (len(ann_d_lines) * lh)

    # Signature box - Annexure D
    c.setFont("TimesNewRoman", 11)
    c.drawString(50, after_d - 10, "Executed on:")
    c.setFont("TimesNewRoman-Bold", 11)
    c.drawString(135, after_d - 10, ann_d_exe_date.strftime('%d-%m-%Y'))
    sig_box_y = after_d - 100
    c.setLineWidth(0.5)
    c.rect(width - 250, sig_box_y, 200, 70)
    c.setFont("TimesNewRoman", 9)
    c.setFillColorRGB(0.5, 0.5, 0.5)
    c.drawString(width - 245, sig_box_y + 56, "Customer Signature")
    c.setFillColorRGB(0, 0, 0)
    c.setFont("TimesNewRoman", 10)
    c.drawString(width - 250, sig_box_y - 16, f"Name: {customer_name}")

    # ================= ANNEXURE E =================
    c.showPage()
    text_y = height - 100
    c.setFont("TimesNewRoman-Bold", 14)
    c.drawCentredString(width/2, height - 70, "Annexure E \u2013 Confirmation no Demand Notice")
    ann_e_lines = [
        f"I, {customer_name} expressly confirm that I have not received demand notice / arbitration notice /",
        "legal notice from any of the lenders described in Annexure A as of the date of signing this agreement.",
        "I understand that the first party has a significantly higher fee structure in case I do not furnish",
        "information regarding any notice prior to signing of this agreement and the first party is entitled to",
        "such higher fee structure if I suppress any similar information. Such fee is only chargeable due to",
        "deliberated suppression of such information, given the legal fees which need to be incurred to represent",
        "my case and provide solution to the legal complication that may arise.",
        "",
        "In case such information is SUPPRESSED by me at the time of agreement signing, the first party has",
        "the option of:",
        "\u2022  Claiming the above upfront fees from me, or",
        "\u2022  Terminating the agreement in the absence of payment of above dues.",
        "",
    ]
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.setLeading(lh)
    for line in ann_e_lines:
        text.textLine(line)
    c.drawText(text)
    after_e = text_y - (len(ann_e_lines) * lh)

    c.setFont("TimesNewRoman", 11)
    c.drawString(50, after_e - 10, "Executed on:")
    c.setFont("TimesNewRoman-Bold", 11)
    c.drawString(135, after_e - 10, ann_e_exe_date.strftime('%d-%m-%Y'))
    sig_box_y = after_e - 100
    c.setLineWidth(0.5)
    c.rect(width - 250, sig_box_y, 200, 70)
    c.setFont("TimesNewRoman", 9)
    c.setFillColorRGB(0.5, 0.5, 0.5)
    c.drawString(width - 245, sig_box_y + 56, "Customer Signature")
    c.setFillColorRGB(0, 0, 0)
    c.setFont("TimesNewRoman", 10)
    c.drawString(width - 250, sig_box_y - 16, f"Name: {customer_name}")

    # ================= ANNEXURE F =================
    c.showPage()
    text_y = height - 100
    c.setFont("TimesNewRoman-Bold", 14)
    c.drawCentredString(width/2, height - 70, "Annexure F \u2013 Permission Letter to Communicate with Creditors and Collection Agencies")
    ann_f_lines = [
        f"I, {customer_name}, hereby authorize M/s. Clear DebtWay Private Limited, its agents and",
        "representatives, to communicate on my behalf with all creditors and collection agencies listed in",
        "Annexure A of this agreement.",
        "",
        "This authorization includes, but is not limited to:",
        "\u2022  Negotiating loan settlements and repayment terms with creditors.",
        "\u2022  Communicating my financial situation to creditors to facilitate settlement.",
        "\u2022  Receiving and responding to settlement offers on my behalf (subject to my approval).",
        "\u2022  Lodging complaints with bank nodal officers, RBI Ombudsman, and regulatory bodies in",
        "   the event of harassment or coercive recovery practices.",
        "\u2022  Representing me in Lok Adalat, arbitration proceedings, and responding to legal notices",
        "   with the assistance of the first party's panel of lawyers.",
        "",
        "This permission is valid for the entire tenure of this agreement and shall stand revoked upon",
        "termination of the agreement by either party.",
        "",
    ]
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.setLeading(lh)
    for line in ann_f_lines:
        text.textLine(line)
    c.drawText(text)
    after_f = text_y - (len(ann_f_lines) * lh)

    c.setFont("TimesNewRoman", 11)
    c.drawString(50, after_f - 10, "Executed on:")
    c.setFont("TimesNewRoman-Bold", 11)
    c.drawString(135, after_f - 10, ann_f_exe_date.strftime('%d-%m-%Y'))
    sig_box_y = after_f - 100
    c.setLineWidth(0.5)
    c.rect(width - 250, sig_box_y, 200, 70)
    c.setFont("TimesNewRoman", 9)
    c.setFillColorRGB(0.5, 0.5, 0.5)
    c.drawString(width - 245, sig_box_y + 56, "Customer Signature")
    c.setFillColorRGB(0, 0, 0)
    c.setFont("TimesNewRoman", 10)
    c.drawString(width - 250, sig_box_y - 16, f"Name: {customer_name}")

    # ================= ANNEXURE G =================
    c.showPage()
    text_y = height - 100
    c.setFont("TimesNewRoman-Bold", 14)
    c.drawCentredString(width/2, height - 70, "Annexure G \u2013 Undertaking")
    ann_g_lines = [
        f"I, {customer_name}, expressly authorize Clear DebtWay Private Limited, its agents and",
        "representatives to communicate with my lenders / creditors for the purpose of negotiation and",
        "settlement of my outstanding unsecured loans.",
        "",
        "I hereby undertake and confirm the following:",
        "",
        "1. I am voluntarily entering into this agreement with full understanding of its terms and conditions.",
        "",
        "2. I confirm that I am in genuine financial distress and am unable to service my loan EMIs as per",
        "   the original repayment schedule.",
        "",
        "3. I understand that loan settlement will have an impact on my credit score and I agree to the",
        "    same as a consequence of pursuing this process.",
        "",
        "4. I will not take any fresh loans or credit cards during the tenure of this agreement without",
        "    prior written consent from the first party.",
        "",
        "5. I will cooperate fully with Clear DebtWay Private Limited and provide all required documents,",
        "    information, and approvals in a timely manner.",
        "",
        "6. I understand and acknowledge that the settlement outcome is at the sole discretion of my",
        "    lenders, and Clear DebtWay Private Limited cannot guarantee any specific settlement amount",
        "    or timeline.",
        "",
        "7. I confirm that all information provided to Clear DebtWay Private Limited is true and correct",
        "    to the best of my knowledge.",
        "",
    ]
    text = c.beginText(50, text_y)
    text.setFont("TimesNewRoman", 12)
    text.setLeading(lh)
    for line in ann_g_lines:
        text.textLine(line)
    c.drawText(text)
    after_g = text_y - (len(ann_g_lines) * lh)

    c.setFont("TimesNewRoman", 11)
    c.drawString(50, after_g - 10, "Executed on:")
    c.setFont("TimesNewRoman-Bold", 11)
    c.drawString(135, after_g - 10, ann_f_exe_date.strftime('%d-%m-%Y'))

    # Two signature boxes side by side for Annexure G
    sig_box_y = after_g - 100
    box_w2 = 180
    box_h2 = 70
    c.setLineWidth(0.5)
    c.rect(50, sig_box_y, box_w2, box_h2)
    c.rect(width - 50 - box_w2, sig_box_y, box_w2, box_h2)

    c.setFont("TimesNewRoman", 9)
    c.setFillColorRGB(0.5, 0.5, 0.5)
    c.drawString(55, sig_box_y + box_h2 - 14, "Authorized Signatory \u2013 Clear DebtWay Pvt. Ltd.")
    c.drawString(width - 50 - box_w2 + 5, sig_box_y + box_h2 - 14, "Customer Signature")
    c.setFillColorRGB(0, 0, 0)
    c.setFont("TimesNewRoman", 10)
    c.drawString(50, sig_box_y - 16, "Name: Clear DebtWay Private Limited.")
    c.drawString(width - 50 - box_w2, sig_box_y - 16, f"Name: {customer_name}")

    c.save()
    print("PDF created:", file_path)
    return file_path