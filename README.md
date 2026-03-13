# Simple Interest Rate Calculator 🖩

A clean, console-based Python tool to calculate compound interest over a set duration.

## 🌟 About This Project

This project was created as part of my coding journey. While it is a small script, I find a lot of satisfaction in building tools that are "small and usable" rather than overly complex. My goal here was to focus on clean logic, user input validation, and creating a reliable, functional utility.

## 🚀 Features

* **Compound Interest Calculation:** Uses the standard formula to project savings growth.
* **Robust Input Validation:** Prevents the program from crashing if a user enters a letter or a negative number.
* **Clean Formatting:** Outputs currency in a human-readable format (e.g., £1,234.56).

## 🛠️ How It Works

The program prompts the user for three pieces of information:

1. The initial investment amount.
2. The annual interest rate (%).
3. The duration of the investment in years.

It then calculates the total using the formula:


$$Total = Investment \times (1 + \frac{Rate}{100})^{Years}$$

## 💻 How to Run

### Windows

Ensure you have Python installed, then simply run:

```bash
python interest_calculator.py
```

### Linux (Recommended Method)

On many Linux distributions, it is best practice to use a virtual environment. You can do this easily via the desktop interface:

1. **Open the Project Folder:** Navigate to where you saved the project folder.
2. **Open Terminal:** Right-click on the project folder and select **"Open in Terminal"**.
3. **Create the Virtual Environment:** Type the following command:
```bash
python3 -m venv venv
```


4. **Activate the Environment:** Type the following command:
```bash
source venv/bin/activate
```


> **Note:** After running this, you should see `(.venv)` appear at the start of your terminal command line. This confirms you are successfully running inside the virtual environment.


5. **Run the Script:**
```bash
python3 interest_calculator.py
```



*(Note: You can type `deactivate` when you are finished to exit the environment.)*

## 🧠 What I Learned

* Implementing `try...except` blocks to handle non-numeric inputs gracefully.
* Using `if __name__ == "__main__":` to follow Python best practices.
* The satisfaction of writing "DRY" (Don't Repeat Yourself) code by using a reusable function for input prompts.

---

## ⚠️ Disclaimer 
This is provided "as is" without warranty of any kind. I am not responsible for any damage, data loss, or issues caused by the use of this Program. **Use it at your own risk.** 