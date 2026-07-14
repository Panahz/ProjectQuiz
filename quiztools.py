# Κανω import το genai και το αρχειο με ονομα config
from google import genai
import config

client = genai.Client(api_key=config.API_KEY)

# Δίνω το prompt στο genai
def get_question(theme):
    """Ζητά ερώτηση από το Gemini. Επιστρέφει λεξικό."""

    prompt = f'''Φτιάξε 1 ερώτηση κουίζ για παιδιά γυμνασίου.
Θεματική: {theme}
Γλώσσα: Ελληνικά

Μην βάλεις εισαγωγικά κείμενα (π.χ. "Ορίστε η ερώτηση").
Μην χρησιμοποιείς μορφοποίηση Markdown (όπως αστεράκια **).
Γράψε ΑΚΡΙΒΩΣ τις παρακάτω 7 γραμμές, με αυτή την ορολογία:

ΕΡΩΤΗΣΗ: [Γράψε την ερώτηση εδώ]
A: [Επιλογή Α]
B: [Επιλογή Β]
C: [Επιλογή C]
D: [Επιλογή D]
ΣΩΣΤΟ: [Μόνο το γράμμα A, B, C ή D]
ΕΞΗΓΗΣΗ: [Μία σύντομη πρόταση]'''

    response = client.models.generate_content(
        model='gemini-3.5-flash',
        contents=prompt
    )

    lines = response.text.strip().split('\n')

    q = {}
    for line in lines:
        line = line.replace('**', '').strip()   # αφαίρεσε τυχόν markdown
        if 'ΕΡΩΤΗΣΗ:' in line:
            q['question']    = line.split('ΕΡΩΤΗΣΗ:')[1].strip()
        elif line.startswith('A:'):
            q['A']           = line.split('A:')[1].strip()
        elif line.startswith('B:'):
            q['B']           = line.split('B:')[1].strip()
        elif line.startswith('C:'):
            q['C']           = line.split('C:')[1].strip()
        elif line.startswith('D:'):
            q['D']           = line.split('D:')[1].strip()
        elif 'ΣΩΣΤΟ:' in line:
            q['correct']     = line.split('ΣΩΣΤΟ:')[1].strip()[0]  # μόνο 1 γράμμα
        elif 'ΕΞΗΓΗΣΗ:' in line:
            q['explanation'] = line.split('ΕΞΗΓΗΣΗ:')[1].strip()

    return q


def ask_player (q, num, total):
    '''Δείχνει ερώτηση και διαβάζει απάντηση. Επιστρέφει True αν σωστή.'''
    print (f'\n{'-' * 35}')
    print (f'Ερώτηση {num}/{total}')
    print (f'\n{'-' * 35}')
    print (q['question'])
    print (f' A: {q["A"]}')
    print(f' B: {q["B"]}')
    print(f' C: {q["C"]}')
    print(f' D: {q["D"]}')

    answer = input ('\n Απάντηση (A/B/C/D): '). upper().strip()

    if answer == q['correct']:
        print (' ✅ ΣΩΣΤΟ! (+1)')
        print (f' 🤖 {q["explanation"]}')
        return True
    else:
        print (f' ❌ ΛΑΘΟΣ! Σωστό: {q["correct"]}: {q[q["correct"]]}')
        print (f' 🤖 {q["explanation"]}')
        return False


def save_score (player, theme, score, total):
    '''Αποθηκεύει αποτελέσματα στο scores.csv.'''
    with open(config.SCORES_FILE, 'a') as f:
        f.write(f'{player},{theme},{score},{total}\n')


def show_leaderboard():
    '''Διαβάζει scores.csv και εμφανίζει αποτελέσματα'''
    scores = []

    with open(config.SCORES_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            scores.append({
                'player': parts[0],
                'theme': parts[1],
                'score': int(parts[2]),
                'total': int(parts[3])
            })

    print ('\n  ΑΠΟΤΕΛΕΣΜΑ')
    print ('-' * 35)
    for s in scores:
        print (f'{s["player"]},{s["theme"]},{s["score"]}/{s["total"]}')