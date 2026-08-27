# Working with numbers

from pyscript import display, document


def adding_numbers(e):

    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)

    # Addition: adds the first number and second number.
    addition = first_number + second_number

    display(
        f'<p>The sum of {first_number} and {second_number} is {addition}.</p>',
        target='result'
    )


def subtracting_numbers(e):

    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)

    # Subtraction: subtracts the second number from the first number.
    subtraction = first_number - second_number

    display(
        f'<p>The difference of {first_number} and {second_number} is {subtraction}.</p>',
        target='result'
    )


def multiplying_numbers(e):

    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)

    # Multiplication: multiplies the first number by the second number.
    multiplication = first_number * second_number

    display(
        f'<p>The product of {first_number} and {second_number} is {multiplication}.</p>',
        target='result'
    )


def dividing_numbers(e):

    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)

    # Division: divides the first number by the second number.
    division = first_number / second_number

    display(
        f'<p>The quotient of {first_number} and {second_number} is {division}.</p>',
        target='result'
    )