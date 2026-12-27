# SIP Calculator

A simple command-line SIP (Systematic Investment Plan) calculator written in Python. It works on Android (Termux or Pydroid 3), Windows, Mac, and Linux.

## What it does

The program asks for:

- Monthly investment amount
- Expected annual return (%)
- Investment period in years
- Expected yearly inflation (%)
- Filer status (yes/no)

It then shows:

- Total invested
- Estimated returns
- Future value
- Tax on returns (15% for filers, 30% for non-filers)
- Value after tax
- Inflation-adjusted value (in today's money)

## Requirements

- Python 3
- No extra modules are needed.

## How to run

### Option 1: Termux (Android)

1. Install Termux, then open it and run:

   ```
   pkg update
   pkg install python git
   ```

2. Download the project:

   ```
   git clone https://github.com/DigitZilla/SIP-calculator.git
   ```

3. Go into the folder and run the program:

   ```
   cd SIP-calculator
   python sip_calculator.py
   ```

### Option 2: Pydroid 3 (Android)

1. Open https://github.com/DigitZilla/SIP-calculator in a browser.
2. Tap `sip_calculator.py`, then tap the download icon.
3. Open the downloaded file in Pydroid 3 and tap the yellow play button.

### Option 3: Windows, Mac, or Linux

1. Install Python 3 from https://www.python.org.
2. Open a terminal and run:

   ```
   git clone https://github.com/DigitZilla/SIP-calculator.git
   cd SIP-calculator
   python sip_calculator.py
   ```

   On Mac and Linux, use `python3` if `python` does not work.

If you do not have git, click the green **Code** button on GitHub, choose **Download ZIP**, unzip it, and run the file as above.

## Example

Input:

```
Monthly investment amount: 20000
Expected annual return (%): 18.66
Investment period in years: 15
Expected yearly inflation (%): 9.74
Are you a filer? (yes/no): yes
```

Output:

```
Total invested            3,600,000.00
Estimated returns        16,094,672.95
Future value             19,694,672.95
Tax                       2,414,200.94
Value after tax          17,280,472.01
Inflation adjusted value  4,286,287.16
```

## How it is calculated

- Monthly rate: `i = annual return / 12 / 100`
- Number of months: `n = years * 12`
- Future value: `monthly * (((1 + i) ** n - 1) / i) * (1 + i)`
- Tax is a flat percentage of the returns.
- Inflation-adjusted value: `value after tax / (1 + inflation / 100) ** years`

## Disclaimer

These results are simplified estimates. They assume a constant return, a flat tax on returns, and constant inflation. They are not financial or tax advice.
