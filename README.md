# SIP Calculator

A simple command-line SIP (Systematic Investment Plan) calculator written in Python. It runs on Pydroid 3 and Termux.

## What it does

Asks for:
- Monthly investment amount
- Expected annual return (%)
- Investment period in years
- Expected yearly inflation (%)
- Filer status (yes/no)

Shows:
- Total invested
- Estimated returns
- Future value
- Tax on returns (15% for filers, 30% for non-filers)
- Value after tax
- Inflation-adjusted value (in today's money)

## How to run

python sip_calculator.py

## Example

Input: 20,000 per month, 18.66% return, 15 years, 9.74% inflation, filer

Result: 3,600,000.00 invested, 19,694,672.95 future value, and 4,286,287.16 inflation-adjusted value after tax.

## Note

These are simplified estimates. They assume a constant return, a flat tax on returns, and constant inflation. They are not financial or tax advice.
