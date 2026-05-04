from .dashboard_overview import render as overview_tab
from .dashboard_sales import render as analytics_tab
from .dashboard_users import render as users_tab

__all__ = ["overview_tab", "analytics_tab",  "users_tab"]