from datetime import date
from dateutil.relativedelta import relativedelta

def get_target_yyyy_mm(months_ago=2):
    """
    Returns the year-month for a specified number of months prior to the current month in yyyy-MM format.
    
    Parameters:
    months_ago (int): The number of months prior to the current month. Default is 2.
    
    Returns:
    str: The target year-month in yyyy-MM format.
    """
    target_date = date.today() - relativedelta(months=months_ago)
    return target_date.strftime("%Y-%m")

def get_month_start_n_months_ago(months_ago: int = 2) -> date:
    """
    Returns the date for the first day of the month for a specified number of months prior to the current month in yyyy-MM-dd format.
    
    Parameters:
    months_ago (int): The number of months prior to the current month. Default is 2.
    
    Returns:
    str: The date for the first day of the target month in yyyy-MM-dd format.
    """
    return date.today().replace(day=1) - relativedelta(months=months_ago)