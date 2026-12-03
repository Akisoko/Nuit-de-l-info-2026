import { $ } from './storage.js';

export function initQuiz() {
    const questions = [...document.querySelectorAll('template[data-question]')];
    let qi = 0;
    let score = 0;
    let answered = false;

    function render() {
        answered = false;
        $('quizFeedback').textContent = '';
        $('quizNext').hidden = true;
        if (qi >= questions.length) {
            $('quiz').replaceChildren($('quizResult').content.cloneNode(true));
            $('quiz').querySelector('[data-score]').textContent = `${score}/${questions.length}`;
            $('quiz').querySelector('[data-result-message]').textContent = score === questions.length
                ? 'Mémoire intacte !' : 'Les archives restent ouvertes pour approfondir votre visite.';
            $('retry').addEventListener('click', reset);
            return;
        }
        $('quiz').replaceChildren(questions[qi].content.cloneNode(true));
    }

    function reset() { qi = 0; score = 0; render(); }

    $('quiz').addEventListener('click', event => {
        const button = event.target.closest('[data-answer]');
        if (!button || answered || qi >= questions.length) return;
        answered = true;
        const question = questions[qi];
        const correct = Number(question.dataset.correct);
        const ok = Number(button.dataset.answer) === correct;
        if (ok) score++;
        $('quiz').querySelectorAll('[data-answer]').forEach(option => {
            option.disabled = true;
            if (Number(option.dataset.answer) === correct) option.classList.add('correct');
        });
        if (!ok) button.classList.add('wrong');
        $('quizFeedback').textContent = (ok ? 'Bonne réponse ! ' : 'Pas tout à fait. ') + question.dataset.explanation;
        $('quizNext').hidden = false;
        $('quizNext').textContent = qi === questions.length - 1 ? 'Voir le résultat' : 'Question suivante →';
        $('quizNext').focus();
    });
    $('quizNext').addEventListener('click', () => {
        qi++;
        render();
        $('quiz').querySelector('button')?.focus();
    });
    render();
    return { reset };
}
