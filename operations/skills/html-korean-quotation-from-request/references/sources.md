# Earlier quotes and price lists

What an organization already holds that a quote is built from, and how each is read.
Read this page before phase 1 when the request comes with an earlier quote, a price list or a spreadsheet, or asks for a quote that was sent to be made again.

## Reading them

- A PDF is read with the host's own file reader or a PDF text tool, a CSV as text, a spreadsheet with whatever the host has for one.
  Where the text cannot be had (a scan, a picture of a sheet), the pages are looked at as pictures, and every figure read that way is listed for confirmation at the preview.
  A figure that cannot be read is asked for.
- From an earlier quote come the recipient's name, the attention line, the job's name, the lines with their names, quantities, units and prices, the terms, the validity as a number of days, the VAT basis, and how the file is named.
  Its layout, its columns and the images on it do not: the form is this skill's, and the logo and the seal come from the supplier record.
- The earlier quote's total goes in `total` and each line's printed amount in its `amount`, so that the helper checks what was read against them.

## An earlier quote's names

- They are used word for word, even where the composition rules would name a line otherwise: the customer holds the earlier sheet and sets the two side by side.
- A name the house style forbids (a middle dot between two nouns) is changed as [house-style.md](/docs/writing/house-style.md) says, and the delivery names the line.
- What stood in a 규격 column for a service moves to the gray line under the name, and the delivery says the column is gone and why ([form-notes.md](form-notes.md)).

## An earlier quote's VAT basis

| The earlier quote | Its line prices |
|---|---|
| Is marked 부가세 별도, or closes with 공급가액 and 부가가치세 under the lines | Are before tax, and are used as they are |
| Carries a tax on every line | The 공급가액 of a line divided by its quantity is the unit price |
| Is marked 부가세 포함 and shows no supply value | Ask for the unit prices before tax; a price that includes the tax is not divided by 1.1 on the skill's own word, since the result is often not a whole won |
| Has no mark | Ask: "Were the prices on <quote> before tax?" By law an unmarked amount reads as including it |

## A price list

- A price list is a source of prices where the user points to one or the records hold one for what was asked.
  A requested line is matched by its model, then by its name.
  A line that matches no entry, or an entry whose model or size differs from the one asked, is asked for in the one question message: "<line> is not on the price list.
  What is its unit price, per <unit>, before tax?"
  Where the customer left the choice of a model to the organization, the question is: "The customer left the model of <line> to you.
  Which model do you offer, and at what unit price, per <unit>, before tax?"
- The list's VAT basis is read from its heading; where it says nothing, the prices are taken as before tax and the preview says so.
- The name on the quote is the customer's word for the thing.
  The model and the size come from the list, into `spec` and `desc`, and so does the counter where the request gives none, since the list's price is per that unit.
- The list itself is internal: no list price beside a lower one, no cost and no margin column reaches the quote.

## The same quote again

A quote that was sent is asked for again: with the other VAT basis, with a correction, or with an effort sheet behind it ([effort-sheet.md](effort-sheet.md)).

- The recipient, the attention line, the job's name, the lines, the prices and the terms are the earlier quote's, on the user's word that it is the same quote; they are not listed again for confirmation, except a figure read from a picture.
- Where the VAT basis changes, the preview names both quote amounts, the earlier one and the new one: a user who meant the earlier figure to become the amount with tax says so there, and the prices are then asked for.
- The new sheet is dated today, and its validity is the earlier quote's period counted from today.
  The preview names both and the earlier quote's last day, since the customer will hold two sheets, and keeping the earlier date and last day is the user's to choose.
- The earlier file stays as it was sent.
  The new one carries its own date in its name, and nothing else is added to it.
  Only where that name is already taken, the earlier quote being of the same day, the preview asks whether the new file replaces it; where both are kept, what differs is typed at the end of `file`: ` (부가세 포함)` or ` (부가세 별도)` for the basis, ` (수정)` for a correction, ` (산출내역서)` for an effort sheet.
- The delivery says what differs from the earlier quote: the basis and the quote amount, the date and the last day of validity, anything corrected, and the sheet that was added.
