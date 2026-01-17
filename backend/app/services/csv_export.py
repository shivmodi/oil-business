"""
CSV Export Service
Exports enquiries data to CSV format for admin download.
"""
import csv
import io
from datetime import datetime
from app.models import Enquiry


def export_enquiries_to_csv(enquiries):
    """
    Convert enquiries to CSV format.
    
    Args:
        enquiries: List of Enquiry model instances
    
    Returns:
        StringIO object containing CSV data
    """
    # Create a string buffer (in-memory file)
    output = io.StringIO()
    
    # Create CSV writer
    writer = csv.writer(output)
    
    # Write header row
    writer.writerow(['ID', 'Name', 'Phone', 'Message', 'Status', 'Created At'])
    
    # Write data rows
    for enquiry in enquiries:
        writer.writerow([
            enquiry.id,
            enquiry.name,
            enquiry.phone,
            enquiry.message,
            enquiry.status,
            enquiry.created_at.strftime('%Y-%m-%d %H:%M:%S')
        ])
    
    # Get the CSV string
    output.seek(0)
    return output


