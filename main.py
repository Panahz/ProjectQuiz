import quiztools
import config

print ('----------------------------')
print ('|   🧠 AI QUIZ MASTER 🧠   |')
print ('----------------------------')
player = input('Πώς σε λένε? ')
print()

while True:

    # Επιλογή θεματικής
    print ('Γεια σου', player,'διάλεξε θεματική: ')
    for key, (name, emoji) in config.THEMES.items():
        print(f' {key}. {emoji} {name} ')
    choice = input ('> ')
    theme_name, theme_emoji = config.THEMES[choice]
    #break

    # Quiz
    score = 0
    print (f'\nΦόρτωση ερωτήσεων... 🤔')

    for i in range (1,config.NUM_QUESTIONS + 1):
        q = quiztools.get_question(theme_name)
        correct = quiztools.ask_player(q, i, config.NUM_QUESTIONS)
        if correct:
            score += 1

    # Αποτελέσματα
    stars = config.STARS.get(score, '')
    print (f'\n 🏆 Σκορ: {score}/{config.NUM_QUESTIONS} {stars}')

    quiztools.save_score(player, theme_name, score, config.NUM_QUESTIONS)
    print ('Αποθηκεύτηκε! ')

    # Τι συνέχεια?
    print ('\n 1. Νέο παιχνίδι 2. Leaderboard 3. Έξοδος')
    again = input ('> ')

    if again == '2':
        quiztools.show_leaderboard()
    elif again != '1':
        print (f'Αντίο {player}! 👋')
        break