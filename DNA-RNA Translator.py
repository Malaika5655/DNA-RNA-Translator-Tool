import tkinter as tk
from tkinter import messagebox, filedialog

codon_table = {
    'UUU': 'F', 'UUC': 'F', 'UUA': 'L', 'UUG': 'L',
    'CUU': 'L', 'CUC': 'L', 'CUA': 'L', 'CUG': 'L',
    'AUU': 'I', 'AUC': 'I', 'AUA': 'I', 'AUG': 'M',
    'GUU': 'V', 'GUC': 'V', 'GUA': 'V', 'GUG': 'V',
    'UCU': 'S', 'UCC': 'S', 'UCA': 'S', 'UCG': 'S',
    'CCU': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
    'ACU': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
    'GCU': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
    'UAU': 'Y', 'UAC': 'Y', 'UAA': 'Stop', 'UAG': 'Stop', 'UGA': 'Stop',
    'CAU': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q',
    'AAU': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
    'GAU': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E',
    'UGU': 'C', 'UGC': 'C', 'UGG': 'W',
    'CGU': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',
    'AGU': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R',
    'GGU': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G'
}

def dna_to_rna(dna):
    return dna.replace('T', 'U')

def translate_rna(rna, codon_table):
    protein = []
    start_codon = 'AUG'
    start_index = rna.find(start_codon)

    if start_index == -1:
        return ''

    for i in range(start_index, len(rna), 3):
        codon = rna[i:i+3]
        if len(codon) != 3:
            continue
        amino_acid = codon_table.get(codon, '')
        if amino_acid == 'Stop':
            break
        if amino_acid:
            protein.append(amino_acid)

    return ''.join(protein)

def reverse_complement(dna):
    complement = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    return ''.join(complement[base] for base in reversed(dna))

def validate_sequence(sequence, is_dna=True):
    valid_bases = set('ATCG') if is_dna else set('AUCG')
    return all(base in valid_bases for base in sequence)

def get_all_reading_frames(dna, is_dna=True):
    frames = {}
    rna_sequence = dna_to_rna(dna) if is_dna else dna

    frames['Frame 1 (5\' to 3\')'] = translate_rna(rna_sequence, codon_table)
    frames['Frame 2 (5\' to 3\')'] = translate_rna(rna_sequence[1:], codon_table)
    frames['Frame 3 (5\' to 3\')'] = translate_rna(rna_sequence[2:], codon_table)

    reverse_comp_dna = reverse_complement(dna) if is_dna else dna
    reverse_comp_rna = dna_to_rna(reverse_comp_dna) if is_dna else reverse_comp_dna

    frames['Frame 4 (3\' to 5\')'] = translate_rna(reverse_comp_rna, codon_table)
    frames['Frame 5 (3\' to 5\')'] = translate_rna(reverse_comp_rna[1:], codon_table)
    frames['Frame 6 (3\' to 5\')'] = translate_rna(reverse_comp_rna[2:], codon_table)

    return frames

def submit_sequence():
    try:
        sequence = sequence_entry.get().strip().upper()
        is_dna = var.get() == 1
        if not validate_sequence(sequence, is_dna):
            messagebox.showerror("Error", "Invalid sequence. Please enter a valid sequence containing only A, T, C, G (for DNA) or A, U, C, G (for RNA).")
            return
        reading_frames = get_all_reading_frames(sequence, is_dna)
        result_text.delete(1.0, tk.END)
        for frame, protein in reading_frames.items():
            result_text.insert(tk.END, f"{frame}: {protein}\n")
    except Exception as e:
        messagebox.showerror("Error", f"Error: {e}")


def protein_to_codons(protein_sequence):
    rna_sequences = []
    for amino_acid in protein_sequence:
        codons = reverse_codon_table.get(amino_acid, [])
        if codons:
            rna_sequences.append(codons[0])
    return ' '.join(rna_sequences)

def submit_sequence():
    try:
        sequence = sequence_entry.get().strip().upper()
        is_dna = var.get() == 1
        if not validate_sequence(sequence, is_dna):
            messagebox.showerror("Error", "Invalid sequence. Please enter a valid sequence containing only A, T, C, G (for DNA) or A, U, C, G (for RNA).")
            return
        reading_frames = get_all_reading_frames(sequence, is_dna)
        result_text.delete(1.0, tk.END)
        for frame, protein in reading_frames.items():
            result_text.insert(tk.END, f"{frame}: {protein}\n")
    except Exception as e:
        messagebox.showerror("Error", f"Error: {e}")

def clear_sequence():
    sequence_entry.delete(0, tk.END)
    result_text.delete(1.0, tk.END)
def open_fasta():
    try:
        file_path = filedialog.askopenfilename(filetypes=[("FASTA files", "*.fasta *.fa")])
        if file_path:
            with open(file_path, 'r') as file:
                lines = file.readlines()
                sequence = ''.join(line.strip() for line in lines if not line.startswith('>')).upper()
                
                # Convert DNA to RNA (replace T with U)
                rna_sequence = dna_to_rna(sequence)
                
                # Format RNA sequence into codons (triplets)
                codon_sequence = ' '.join([rna_sequence[i:i+3] for i in range(0, len(rna_sequence), 3) if len(rna_sequence[i:i+3]) == 3])
                
                # Display the formatted codon sequence
                result_text.delete(1.0, tk.END)
                result_text.insert(tk.END, codon_sequence)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to open file: {e}")



def translate_fasta_start_stop():
    try:
        file_path = filedialog.askopenfilename(filetypes=[("FASTA files", "*.fasta *.fa")])
        if file_path:
            with open(file_path, 'r') as file:
                lines = file.readlines()
                sequences = ''.join(line.strip() for line in lines if not line.startswith('>')).upper()
                rna_sequence = dna_to_rna(sequences)
                start_codon = 'AUG'
                stop_codons = ['UAA', 'UAG', 'UGA']
                protein_sequences = []
                
                # Find the first occurrence of the start codon
                start_index = rna_sequence.find(start_codon)
                while start_index != -1:
                    protein_sequence = []
                    for i in range(start_index, len(rna_sequence), 3):
                        codon = rna_sequence[i:i+3]
                        if len(codon) < 3:
                            break  # Break if the codon is incomplete
                        if codon in stop_codons:
                            break  # Stop if we hit a stop codon
                        amino_acid = codon_table.get(codon, '')
                        if amino_acid:
                            protein_sequence.append(amino_acid)
                    
                    if protein_sequence:  # Only add if there is a valid sequence
                        protein_sequences.append(''.join(protein_sequence))
                    
                    # Continue searching for another start codon after the current one
                    start_index = rna_sequence.find(start_codon, start_index + 1)

                # Clear the text box and insert the results
                result_text.delete(1.0, tk.END)
                for idx, seq in enumerate(protein_sequences):
                    result_text.insert(tk.END, f"Sequence {idx + 1}: {seq}\n")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to open file: {e}")


# Create GUI
root = tk.Tk()
root.title("DNA/RNA Translator")
root.geometry("800x600")
root.configure(bg="#E0F7FA")  # Soft teal background color

# Sequence input
tk.Label(root, text="Enter DNA/RNA Sequence:", bg="#E0F7FA", fg="#2D3E50", font=("Arial", 12, "bold")).pack(pady=10)
sequence_entry = tk.Entry(root, width=80, font=("Arial", 10))
sequence_entry.pack()

# DNA or RNA selection
var = tk.IntVar(value=1)
tk.Radiobutton(root, text="DNA", variable=var, value=1, bg="#E0F7FA", fg="#2D3E50", font=("Arial", 10)).pack()
tk.Radiobutton(root, text="RNA", variable=var, value=2, bg="#E0F7FA", fg="#2D3E50", font=("Arial", 10)).pack()
# Nucleotide buttons
def append_nucleotide(nucleotide):
    current_sequence = sequence_entry.get()
    sequence_entry.delete(0, tk.END)
    sequence_entry.insert(0, current_sequence + nucleotide)

nucleotide_frame = tk.Frame(root, bg="#E0F7FA")
nucleotide_frame.pack(pady=10)

for nucleotide in ['A', 'T', 'C', 'G']:
    btn = tk.Button(nucleotide_frame, text=nucleotide, command=lambda n=nucleotide: append_nucleotide(n), width=5, font=("Arial", 12))
    btn.pack(side=tk.LEFT, padx=5)
# Result display area
result_text = tk.Text(root, wrap=tk.WORD, width=80, height=20, bg="White", font=("Arial", 10))  # Lighter teal for results box
result_text.pack(pady=10)

# Button frame and buttons
button_frame = tk.Frame(root, bg="#E0F7FA")
button_frame.pack()

submit_button = tk.Button(button_frame, text="Submit", command=submit_sequence, bg="#4DB6AC", fg="white", font=("Arial", 10, "bold"), width=10)
submit_button.grid(row=0, column=0, padx=10, pady=5)

clear_button = tk.Button(button_frame, text="Clear", command=clear_sequence, bg="#4DB6AC", fg="white", font=("Arial", 10, "bold"), width=10)
clear_button.grid(row=0, column=1, padx=10, pady=5)

open_button = tk.Button(button_frame, text="Browse Translate Full FASTA", command=open_fasta, bg="#4DB6AC", fg="white", font=("Arial", 10, "bold"), width=23)
open_button.grid(row=0, column=2, padx=10, pady=5)

translate_button = tk.Button(button_frame, text="Browse FASTA Start-Stop", command=translate_fasta_start_stop, bg="#4DB6AC", fg="white", font=("Arial", 10, "bold"), width=20
)
translate_button.grid(row=0, column=3, padx=10, pady=5)

root.mainloop()
