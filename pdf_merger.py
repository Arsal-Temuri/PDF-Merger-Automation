"""
PDF Merger Automation :)
A simple tool to merge selected PDF files from a folder.
"""

import os  # For file and folder operations
from pathlib import Path  # For handling file paths

# Try to import PDF merger library (pypdf is preferred, PyPDF2 is fallback)
try:
    from pypdf import PdfMerger  # Try newer pypdf library first
except ImportError:
    try:
        from PyPDF2 import PdfMerger  # Fall back to PyPDF2 if pypdf not available
    except ImportError:
        # If neither library is installed, inform user and exit
        print("Error: pypdf or PyPDF2 library is not installed.")
        print("Please install it using: pip install pypdf")
        exit(1)


def get_pdf_files(folder_path):
    """
    Get all PDF files from the specified folder.

    Args:
        folder_path (str): Path to the folder containing PDF files

    Returns:
        list: List of PDF file names
    """
    try:
        # Get all files with .pdf extension (case insensitive)
        # List comprehension filters only PDF files from the directory
        pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]
        # Return sorted list for consistent ordering
        return sorted(pdf_files)
    except FileNotFoundError:
        # Handle case where the folder path doesn't exist
        print(f"Error: Folder '{folder_path}' not found.")
        return None
    except PermissionError:
        # Handle case where user doesn't have permission to access folder
        print(f"Error: Permission denied to access '{folder_path}'.")
        return None


def display_pdf_files(pdf_files):
    """
    Display PDF files with numbers for selection.

    Args:
        pdf_files (list): List of PDF file names
    """
    # Print a formatted header
    print("\n" + "=" * 60)
    print("Available PDF Files:")
    print("=" * 60)
    # Loop through files and display with numbers (starting from 1)
    for idx, filename in enumerate(pdf_files, start=1):
        print(f"{idx}. {filename}")
    # Print footer separator
    print("=" * 60 + "\n")


def get_user_selection(pdf_files):
    """
    Get user's selection of PDF files to merge.

    Args:
        pdf_files (list): List of PDF file names

    Returns:
        list: List of selected PDF file names in order, or None if invalid
    """
    try:
        # Get user input for file selection
        selection = input(
            "Enter the numbers of PDFs to merge (comma separated, e.g., 1,3,2): "
        ).strip()

        # Check if user entered anything
        if not selection:
            print("Error: No selection entered.")
            return None

        # Parse the selection: split by comma and convert to integers
        selected_indices = [int(num.strip()) for num in selection.split(",")]

        # Validate each index and build list of selected files
        selected_files = []
        for idx in selected_indices:
            # Check if index is within valid range (1 to number of files)
            if idx < 1 or idx > len(pdf_files):
                print(
                    f"Error: Invalid number '{idx}'. Please choose between 1 and {len(pdf_files)}."
                )
                return None
            # Add corresponding file (subtract 1 because list is 0-indexed)
            selected_files.append(pdf_files[idx - 1])

        return selected_files

    except ValueError:
        # Handle case where user enters non-numeric values
        print("Error: Invalid input. Please enter numbers separated by commas.")
        return None


def merge_pdfs(folder_path, selected_files, output_filename):
    """
    Merge selected PDF files into a single PDF.

    Args:
        folder_path (str): Path to the folder containing PDF files
        selected_files (list): List of PDF file names to merge
        output_filename (str): Name of the output PDF file

    Returns:
        bool: True if successful, False otherwise
    """
    # Create a PdfMerger object to combine PDF files
    merger = PdfMerger()

    try:
        # Print progress header
        print("\n" + "-" * 60)
        print("Merging PDFs...")
        print("-" * 60)

        # Add each PDF to the merger in the order specified
        for idx, filename in enumerate(selected_files, start=1):
            # Construct full path to the PDF file
            file_path = os.path.join(folder_path, filename)
            # Show progress to user
            print(f"[{idx}/{len(selected_files)}] Adding: {filename}")
            # Append PDF to merger object
            merger.append(file_path)

        # Ensure output filename has .pdf extension
        if not output_filename.lower().endswith(".pdf"):
            output_filename += ".pdf"

        # Create full output path by joining folder path and filename
        output_path = os.path.join(folder_path, output_filename)

        # Check if output file already exists to avoid accidental overwrites
        if os.path.exists(output_path):
            # Ask user if they want to overwrite existing file
            overwrite = (
                input(
                    f"\nWarning: '{output_filename}' already exists. Overwrite? (y/n): "
                )
                .strip()
                .lower()
            )
            # If user doesn't confirm, cancel the operation
            if overwrite != "y":
                print("Merge cancelled.")
                merger.close()  # Clean up merger object
                return False

        # Write the merged PDF to disk
        merger.write(output_path)
        # Close the merger to free up resources
        merger.close()

        print("-" * 60)
        print(f"✓ Success! Merged PDF saved as: {output_filename}")
        print(f"  Location: {output_path}")
        print("-" * 60 + "\n")

        return True

    except Exception as e:
        print(f"\nError during merging: {str(e)}")
        merger.close()
        return False


def main():
    """
    Main function to run the PDF merger program.
    """
    print("\n" + "=" * 60)
    print("PDF MERGER AUTOMATION")
    print("=" * 60 + "\n")

    # Step 1: Get folder path from user
    folder_path = input("Enter the folder path containing PDF files: ").strip()

    # Remove quotes if user wrapped path in quotes (common when copying paths)
    folder_path = folder_path.strip('"').strip("'")

    # Validate that the folder exists
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid folder.")
        return

    # Step 2: Get all PDF files from the folder
    print("\nScanning folder for PDF files...")
    pdf_files = get_pdf_files(folder_path)

    # Check if function returned None (indicating an error occurred)
    if pdf_files is None:
        return

    # Check if folder is empty (no PDF files found)
    if len(pdf_files) == 0:
        print("Error: No PDF files found in the specified folder.")
        return

    # Inform user how many PDFs were found
    print(f"Found {len(pdf_files)} PDF file(s).")

    # Step 3: Display PDF files
    display_pdf_files(pdf_files)

    # Step 4: Get user selection of which PDFs to merge
    selected_files = get_user_selection(pdf_files)

    # Check if selection was invalid
    if selected_files is None:
        return

    # Ensure at least 2 files are selected (can't merge just 1 file)
    if len(selected_files) < 2:
        print("Error: Please select at least 2 PDF files to merge.")
        return

    # Show user their selection for confirmation
    print(f"\nYou selected {len(selected_files)} file(s) to merge:")
    for idx, filename in enumerate(selected_files, start=1):
        print(f"  {idx}. {filename}")

    # Step 5: Get output filename from user
    output_filename = input(
        "\nEnter the output PDF filename (without extension): "
    ).strip()

    # Ensure filename is not empty
    if not output_filename:
        print("Error: Output filename cannot be empty.")
        return

    # Remove any invalid characters from filename that Windows doesn't allow
    # These characters can't be used in Windows filenames
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        output_filename = output_filename.replace(char, "_")

    # Step 6: Merge the selected PDFs
    success = merge_pdfs(folder_path, selected_files, output_filename)

    # Show final message based on success or failure
    if success:
        print("Thank you for using PDF Merger Automation!")
    else:
        print("Merge operation failed.")


# This ensures the script only runs when executed directly (not when imported)
if __name__ == "__main__":
    try:
        # Run the main program
        main()
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n\nOperation cancelled by user.")
    except Exception as e:
        # Catch any unexpected errors
        print(f"\nUnexpected error: {str(e)}")
