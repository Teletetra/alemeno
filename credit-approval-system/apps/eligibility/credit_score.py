from datetime import date
from django.db.models import Sum
from apps.loans.models import Loan

 

def calculate_credit_score(customer):
  
  def debt_check(customer):

    total_active_loans = (
        Loan.objects.filter(customer=customer, is_active=True)
        .aggregate(Sum("loan_amount"))["loan_amount__sum"] or 0
    )

    if total_active_loans > customer.approved_limit:
        return False

    return True
  def repayment_score(customer):

    loans = Loan.objects.filter(customer=customer)

    total_emis = 0
    paid_on_time = 0

    for loan in loans:
        total_emis += loan.tenure
        paid_on_time += loan.emis_paid_on_time

    if total_emis == 0:
        return 35

    ratio = paid_on_time / total_emis

    return round(ratio * 35)

  def loan_count_score(customer):

    count = Loan.objects.filter(customer=customer).count()

    if count <= 2:
        return 20
    elif count <= 5:
        return 12
    elif count <= 8:
        return 6
    return 2

  def current_year_score(customer):

    current_year = date.today().year

    count = Loan.objects.filter(
        customer=customer,
        start_date__year=current_year
    ).count()

    if count == 0:
        return 15
    elif count <= 2:
        return 10
    return 5
  
  def loan_volume_score(customer):

    total_volume = (
        Loan.objects.filter(customer=customer)
        .aggregate(Sum("loan_amount"))["loan_amount__sum"] or 0
    )

    ratio = total_volume / customer.approved_limit

    if ratio < 0.5:
        return 20
    elif ratio < 1:
        return 12
    return 5
  
  def calculate_credit_score(customer):

    if not debt_check(customer):
        return 0

    score = 0

    score += repayment_score(customer)
    score += loan_count_score(customer)
    score += current_year_score(customer)
    score += loan_volume_score(customer)

    return min(score, 100)