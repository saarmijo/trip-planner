from decimal import Decimal, InvalidOperation
from django.shortcuts import render


def home(request):
    """Display the Trip Planner home page."""
    return render(request, 'planner/home.html')


def trip_planner(request):
    """Display the trip form and process submitted expenses."""

    # Display the form when the user first visits the page.
    if request.method == 'GET':
        return render(request, 'planner/trip_planner.html')

    # Collect the destination entered by the user.
    destination = request.POST.get('destination', '').strip()

    # List the expense categories and their form field names.
    expense_fields = {
        'Activities and entertainment': 'activities',
        'Transportation': 'transportation',
        'Lodging': 'lodging',
        'Food': 'food',
        'Other expenses': 'other',
    }

    expenses = {}
    errors = []

    # Convert each submitted expense into a decimal number.
    for category, field_name in expense_fields.items():
        try:
            amount = Decimal(request.POST.get(field_name, '0'))

            # Expenses cannot be negative.
            if not amount.is_finite() or amount < 0:
                errors.append(f'{category} must be a valid non-negative amount.')
            else:
                expenses[category] = amount

        except (InvalidOperation, TypeError):
            errors.append(f'Please enter a valid amount for {category.lower()}.')

    # Make sure the user entered a destination.
    if not destination:
        errors.append('Please enter a destination.')

    # Return to the form if any information is invalid.
    if errors:
        return render(request, 'planner/trip_planner.html', {
            'errors': errors,
            'destination': destination,
        })

    # Add all expense categories to calculate the total.
    total = sum(expenses.values(), Decimal('0.00'))

    # Send the results to the summary page.
    return render(request, 'planner/summary.html', {
        'destination': destination,
        'expenses': expenses,
        'total': total,
    })
