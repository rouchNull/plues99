import click
import os
import sys
from input_handler import parse_input_args, ValidationError
from combination_engine import count_variations, generate_variations
from exporter import export_to_excel
from colorama import init, Fore, Style
import logging

# Initialize colorama
init()

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

# Threshold for warning about large number of combinations
WARNING_THRESHOLD = 50000

# ASCII Art with proper escaping
ASCII_ART = f"""{Fore.CYAN}
    ____                        __  __                                  
   / __ \\___  _________  ____  / /_/ /_  __  ______  ____  ____  _____
  / /_/ / _ \\/ ___/ __ \\/ __ \\/ __/ __ \\/ / / / __ \\/ __ \\/ __ \\/ ___/
 / ____/  __/ /  / /_/ / / / / /_/ / / /_/ / / / / / / / / / / (__  ) 
/_/    \\___/_/  / .___/_/ /_/\\__/_/ /_/_/\\__, /_/ /_/_/ /_/_/ /_/____/  
               /_/                                                       
{Fore.YELLOW}                 x.xx@plus99.com{Fore.RESET}
"""

@click.command()
@click.option('--force', '-f', is_flag=True, help='Force execution even if the number of combinations is large.')
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose output and progress bar.')
@click.option('--output', '-o', default=None, help='Default output Excel file path (can be overridden in interactive prompt).')
def cli(force, verbose, output):
    """
    Gmail Dot Variator: Generate all possible Gmail address variations by inserting dots.
    Runs in interactive mode asking for email and output path.
    """
    try:
        # Show ASCII art
        print(ASCII_ART)
        
        # Step 1: Get email from user (interactive)
        while True:
            print()  # New line for spacing
            try:
                email = input('Ingrese su correo de Gmail: ').strip()
                if email == '':
                    print(f"{Fore.YELLOW}El correo no puede estar vacío. Por favor, intente de nuevo.{Style.RESET_ALL}")
                    continue
                break
            except EOFError:
                print()  # For a clean new line
                logger.info(f"{Fore.YELLOW}Operación cancelada por el usuario (EOF).{Style.RESET_ALL}")
                sys.exit(0)
            except KeyboardInterrupt:
                logger.info(f"\n{Fore.YELLOW}Operación interrumpida por el usuario.{Style.RESET_ALL}")
                sys.exit(0)
         
        # Step 2: Get output path from user (interactive, with optional default from --output)
        try:
            if output is not None:
                prompt_text = f'Ingrese la ruta de salida para el Excel (deje vacío para usar "{output}"): '
            else:
                prompt_text = 'Ingrese la ruta de salida para el Excel (deje vacío para usar un nombre generado automáticamente): '
             
            output_input = input(prompt_text).strip()
        except EOFError:
            output_input = ''  # Treat EOF as empty input
        except KeyboardInterrupt:
            logger.info(f"\n{Fore.YELLOW}Operación interrumpida por el usuario.{Style.RESET_ALL}")
            sys.exit(0)
         
        # Determine the final output path
        if output_input == '':
            if output is not None:
                # Use the provided --output value as the path
                output_path = output
            else:
                # We'll generate a default later after we have the base_username
                output_path = None  # Signal to generate default later
        else:
            output_path = output_input
         
        # Step 3: Parse and validate input (using the provided email and the output_path we have so far)
        # Note: output_path might be None here, which means we need to generate a default after validation
        if verbose:
            logger.info(f"{Fore.BLUE}Validando entrada...{Style.RESET_ALL}")
        input_data = parse_input_args(email, output_path, force, verbose)
        if verbose:
            logger.info(f"{Fore.GREEN}Entrada validada exitosamente.{Style.RESET_ALL}")
         
        # Step 4: Extract base username and domain
        local_part, domain = input_data.email.split('@')
        base_username = local_part.replace('.', '')
         
        # Step 5: If we still need to generate a default output path (because user left it empty and --output was not provided), do it now
        if input_data.output is None:
            # Generate a default filename
            from datetime import datetime
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            default_filename = f'variaciones_{base_username}_{timestamp}.xlsx'
            output_path = os.path.join(os.getcwd(), default_filename)
            # Update input_data with the generated output path for consistent logging
            # Note: We cannot change input_data.output because it's a pydantic model, but we don't need to for the rest of the flow
            # We'll use our local output_path variable for the export step.
        else:
            output_path = input_data.output
         
        # Step 6: Calculate number of combinations and warn if necessary
        num_combinations = count_variations(base_username)
        if verbose:
            logger.info(f"{Fore.BLUE}Nombre de usuario base: {base_username}{Style.RESET_ALL}")
            logger.info(f"{Fore.BLUE}Dominio: {domain}{Style.RESET_ALL}")
            logger.info(f"{Fore.BLUE}Número de combinaciones: {num_combinations}{Style.RESET_ALL}")
         
        if num_combinations > WARNING_THRESHOLD and not input_data.force:
            logger.warning(f"{Fore.YELLOW}Advertencia: Generar {num_combinations} combinaciones puede tomar un tiempo y producir un archivo grande.{Style.RESET_ALL}")
            if not click.confirm(f'{Fore.YELLOW}¿Desea continuar?{Style.RESET_ALL}', default=False):
                logger.info(f"{Fore.RED}Operación cancelada por el usuario.{Style.RESET_ALL}")
                sys.exit(0)
         
        # Step 7: Generate variations
        if verbose:
            logger.info(f"{Fore.BLUE}Generando variaciones...{Style.RESET_ALL}")
        variations_generator = generate_variations(base_username)
         
        # Step 8: Export to Excel
        if verbose:
            logger.info(f"{Fore.BLUE}Exportando a Excel...{Style.RESET_ALL}")
        export_to_excel(variations_generator, domain, output_path, verbose=input_data.verbose)
         
        # Step 9: Show summary
        logger.info(f"{Fore.GREEN}¡Éxito!{Style.RESET_ALL}")
        logger.info(f"Generadas {num_combinations} variaciones de correo.")
        logger.info(f"Guardado en: {os.path.abspath(output_path)}")
         
    except ValidationError as e:
        logger.error(f"{Fore.RED}Error de validación:{Style.RESET_ALL}")
        for error in e.errors():
            logger.error(f"  - {error['msg']}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"{Fore.RED}Ocurrió un error inesperado:{Style.RESET_ALL} {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    cli()