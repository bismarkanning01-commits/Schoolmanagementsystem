# Schoolmanagementsystem

## Student ID cards and arrival scanning

Open **Students** and choose **ID Card** to generate and print a student's QR ID
card. From a class's **Attendance** page, scan the card with the camera or a
connected QR scanner to mark the student present and notify their parent or
guardian by SMS. Camera access requires HTTPS or localhost. SMS delivery
requires `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, and `TWILIO_FROM_NUMBER`
environment variables.

After registering a school, copy its **Admin Login** URL from the Super Admin
Schools table and send it with the admin credentials. The path identifies that
school and prevents credentials for another school from signing in through
that link.

## Finance

The Finance area supports class/term fee schedules and custom fee categories,
student discounts and waivers, automatic active-term invoices for new or
promoted students, partial payments, manual Card recording, numbered printable
receipts, and overpayment credit applied to the next invoice. It also includes
expense submission and administrator approval, receipt attachments, petty cash,
term budgets, debtor SMS reminders, reports, and a finance audit trail.

Payroll and WhatsApp messaging are not included in this phase. Payment and
attendance SMS require the existing Twilio environment variables.