import re
import os
from pydantic import BaseModel, validator, ValidationError
from typing import Optional

class InputData(BaseModel):
    email: str
    output: Optional[str] = None
    force: bool = False
    verbose: bool = False

    @validator('email')
    def validate_gmail_email(cls, v):
        # Regular expression for general email validation
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, v):
            raise ValueError('Invalid email format')
        
        # Extract domain and local part
        local_part, domain = v.split('@')
        
        # Validate Gmail domain (including googlemail.com)
        if domain.lower() not in ['gmail.com', 'googlemail.com']:
            raise ValueError('Email domain must be gmail.com or googlemail.com')
        
        # Remove any existing dots in the local part to get the base username
        base_username = local_part.replace('.', '')
        
        # Validate that the base username contains only alphanumeric characters
        if not base_username.isalnum():
            raise ValueError('Local part must contain only alphanumeric characters (dots are removed for processing)')
        
        # Store the base username and domain for later use
        # We'll return a dictionary with the validated data, but note: Pydantic validators should return the value
        # We are going to override the email field with the base username and domain? Actually, we want to keep the original email for reference?
        # Let's change approach: we will not store the base username in the model, but we can compute it later.
        # Instead, we will validate and then in the CLI we can compute the base username.
        # But the validator must return the original string (or a transformed string). We want to keep the original email for the user to see?
        # However, the combination engine needs the base username (without dots). We can compute it in the CLI after validation.
        # So we just validate and return the original email.
        return v

    @validator('output')
    def validate_output_path(cls, v):
        if v is None:
            return v
        # Check if the directory exists
        output_dir = os.path.dirname(v)
        if output_dir and not os.path.exists(output_dir):
            raise ValueError(f'Output directory does not exist: {output_dir}')
        # Check if we have write permission to the directory
        if output_dir and not os.access(output_dir, os.W_OK):
            raise ValueError(f'No write permission to directory: {output_dir}')
        return v

def parse_input_args(email: str, output: Optional[str], force: bool, verbose: bool) -> InputData:
    """
    Parse and validate input arguments.
    Returns an InputData object if validation passes.
    Raises ValidationError if validation fails.
    """
    try:
        input_data = InputData(
            email=email,
            output=output,
            force=force,
            verbose=verbose
        )
        return input_data
    except ValidationError as e:
        # We'll raise a more user-friendly error, but for now we re-raise
        raise e