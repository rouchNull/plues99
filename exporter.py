import os
from openpyxl import Workbook
from openpyxl.styles import Font
from tqdm import tqdm
import logging

logger = logging.getLogger(__name__)

def export_to_excel(variations, domain, output_path, verbose=False):
    """
    Export a list of email variations to an Excel file.
    
    Args:
        variations: List of username variations (strings)
        domain: The domain part of the email (e.g., 'gmail.com')
        output_path: Path to the output Excel file
        verbose: If True, show progress bar
    
    Returns:
        None
    """
    # Create a new workbook and select the active worksheet
    wb = Workbook()
    ws = wb.active
    ws.title = "Variaciones"
    
    # Add header
    header = "Correo Electrónico Generado"
    ws['A1'] = header
    ws['A1'].font = Font(bold=True)
    
    # Prepare the data: each variation is username@domain
    # We'll write row by row, but for large data we use tqdm for progress
    data = []
    for i, username in enumerate(variations, start=2):  # start at row 2 (after header)
        email = f"{username}@{domain}"
        data.append([email])
    
    # If verbose, show progress bar while writing data
    if verbose:
        logger.info("Writing data to Excel...")
        for row_idx, row in enumerate(tqdm(data, desc="Writing rows"), start=2):
            ws[f'A{row_idx}'] = row[0]
    else:
        for row_idx, row in enumerate(data, start=2):
            ws[f'A{row_idx}'] = row[0]
    
    # Adjust column width
    ws.column_dimensions['A'].width = 30
    
    # Save the workbook
    try:
        wb.save(output_path)
        logger.info(f"Excel file saved successfully to {output_path}")
    except PermissionError:
        logger.error(f"Permission denied: Unable to write to {output_path}")
        raise
    except Exception as e:
        logger.error(f"Failed to save Excel file: {e}")
        raise