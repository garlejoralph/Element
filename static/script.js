class PeriodicTableGame {
    constructor() {
        this.elements = {};
        this.currentQuestion = null;
        this.score = 0;
        this.currentQuestionNumber = 1;
        this.totalQuestions = 30;
        this.gameActive = false;
        this.gameMode = 'periodic_table';
        this.difficulty = 'medium';
        this.questionHistory = []; // Track all questions and answers
        
        this.init();
    }

    async init() {
        await this.loadElements();
        this.setupEventListeners();
        this.createPeriodicTable();
        
        // Initialize game mode display after everything is set up
        setTimeout(() => this.onGameModeChange(), 100);
    }

    async loadElements() {
        try {
            const response = await fetch('/api/elements');
            this.elements = await response.json();
        } catch (error) {
            console.error('Error loading elements:', error);
        }
    }

    setupEventListeners() {
        document.getElementById('startBtn').addEventListener('click', () => this.startGame());
        document.getElementById('restartBtn').addEventListener('click', () => this.restartGame());
        document.getElementById('backBtn').addEventListener('click', () => this.backToHome());
        
        // Results buttons
        document.getElementById('playAgainBtn').addEventListener('click', () => this.playAgain());
        document.getElementById('newGameBtn').addEventListener('click', () => this.newGame());
        
        // Element combination buttons
        document.getElementById('combineBtn').addEventListener('click', () => this.combineElements());
        document.getElementById('clearBtn').addEventListener('click', () => this.clearCombination());
        
        // Element selection change handlers (now handled by periodic table clicks)
        // No longer needed since we use direct periodic table selection
        
        // Game mode change handlers
        document.querySelectorAll('input[name="gameMode"]').forEach(radio => {
            radio.addEventListener('change', () => this.onGameModeChange());
        });
        
        // Fill in the blanks
        document.getElementById('submitFillBlanks').addEventListener('click', () => this.submitFillBlanks());
        document.getElementById('fillBlanksInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.submitFillBlanks();
        });
        
        // True/False buttons
        document.getElementById('trueBtn').addEventListener('click', () => this.submitTrueFalse(true));
        document.getElementById('falseBtn').addEventListener('click', () => this.submitTrueFalse(false));
    }

    createPeriodicTable() {
        const tableContainer = document.getElementById('periodicTable');
        const grid = document.createElement('div');
        grid.className = 'table-grid';
        
        // Create the periodic table layout
        const layout = this.getPeriodicTableLayout();
        
        layout.forEach(cell => {
            const elementDiv = document.createElement('div');
            
            if (cell === null) {
                elementDiv.className = 'empty';
            } else {
                const element = this.elements[cell];
                const categoryClass = element.category.toLowerCase().replace(/\s+/g, '-');
                
                elementDiv.className = `element ${categoryClass}`;
                elementDiv.dataset.atomicNumber = cell;
                elementDiv.innerHTML = `
                    <span class="atomic-number">${cell}</span>
                    <span class="symbol">${element.symbol}</span>
                    <span class="element-name">${element.name}</span>
                `;
                
                elementDiv.addEventListener('click', () => this.selectElement(cell));
            }
            
            grid.appendChild(elementDiv);
        });
        
        tableContainer.appendChild(grid);
    }

    getPeriodicTableLayout() {
        // This creates the proper periodic table layout with gaps for lanthanides and actinides
        const layout = [];
        
        // Period 1
        layout.push(1, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 2);
        
        // Period 2
        layout.push(3, 4, null, null, null, null, null, null, null, null, null, null, 5, 6, 7, 8, 9, 10);
        
        // Period 3
        layout.push(11, 12, null, null, null, null, null, null, null, null, null, null, 13, 14, 15, 16, 17, 18);
        
        // Period 4
        layout.push(19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36);
        
        // Period 5
        layout.push(37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54);
        
        // Period 6
        layout.push(55, 56, 57, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86);
        
        // Period 7
        layout.push(87, 88, 89, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118);
        
        return layout;
    }

    async startGame() {
        // Get selected game mode and difficulty
        this.gameMode = document.querySelector('input[name="gameMode"]:checked').value;
        
        // Hide setup, show game controls
        document.getElementById('gameSetup').style.display = 'none';
        document.getElementById('gameControls').style.display = 'block';
        document.getElementById('questionSection').style.display = 'block';
        
        // Show/hide periodic table based on game mode
        document.getElementById('periodicTable').style.display = 
            this.gameMode === 'periodic_table' || this.gameMode === 'element_combination' ? 'block' : 'none';
        
        if (this.gameMode === 'element_combination') {
            this.startElementCombinationMode();
        } else {
            // Get difficulty only for question-based modes
            this.difficulty = document.querySelector('input[name="difficulty"]:checked').value;
            this.gameActive = true;
            this.score = 0;
            this.currentQuestionNumber = 1;
            this.questionHistory = [];
            this.updateScore();
            this.updateProgress();
            this.loadNewQuestion();
        }
    }

    backToHome() {
        // End current game and return to setup
        this.endGame();
        
        // Hide game elements and show setup
        document.getElementById('gameSetup').style.display = 'block';
        document.getElementById('gameControls').style.display = 'none';
        document.getElementById('questionSection').style.display = 'none';
        document.getElementById('resultsSection').style.display = 'none';
        
        // Restore game info visibility
        document.querySelector('.game-info').style.display = 'flex';
        
        // Show periodic table by default
        document.getElementById('periodicTable').style.display = 'block';
        
        // Reset difficulty section visibility
        this.onGameModeChange();
        
        // Clear any element selections for element combination mode
        if (this.selectedElement1 || this.selectedElement2) {
            this.clearElementSelection(1);
            this.clearElementSelection(2);
        }
    }

    restartGame() {
        this.endGame();
        this.startGame();
    }

    updateProgress() {
        document.getElementById('questionNumber').textContent = this.currentQuestionNumber;
        document.getElementById('totalQuestions').textContent = this.totalQuestions;
    }

    endGame() {
        this.gameActive = false;
        
        // Hide game controls, show results
        document.getElementById('gameControls').style.display = 'none';
        document.getElementById('questionSection').style.display = 'none';
        document.getElementById('periodicTable').style.display = 'none';
        
        // Show results
        this.showResults();
    }

    async loadNewQuestion() {
        if (!this.gameActive) return;
        
        try {
            const response = await fetch(`/api/new_question?mode=${this.gameMode}&difficulty=${this.difficulty}`);
            this.currentQuestion = await response.json();
            
            // Update total questions from server
            this.totalQuestions = this.currentQuestion.total_questions;
            this.updateProgress();
            
            // Hide all question modes first
            document.querySelectorAll('.question-mode').forEach(mode => {
                mode.style.display = 'none';
            });
            
            // Show the appropriate question mode
            this.displayQuestion();
            
            // Clear previous selection states
            document.querySelectorAll('.element').forEach(el => {
                el.classList.remove('correct', 'incorrect', 'disabled');
            });
            
            document.getElementById('feedback').textContent = '';
            
        } catch (error) {
            console.error('Error loading new question:', error);
        }
    }

    displayQuestion() {
        // Hide all question modes first
        document.querySelectorAll('.question-mode').forEach(mode => {
            mode.style.display = 'none';
        });
        
        // Show the appropriate question mode
        switch (this.gameMode) {
            case 'periodic_table':
                document.getElementById('periodicTableMode').style.display = 'block';
                break;
            case 'fill_blanks':
                document.getElementById('fillBlanksMode').style.display = 'block';
                this.displayFillBlanks();
                break;
            case 'multiple_choice':
                document.getElementById('multipleChoiceMode').style.display = 'block';
                this.displayMultipleChoice();
                break;
            case 'true_false':
                document.getElementById('trueFalseMode').style.display = 'block';
                this.displayTrueFalse();
                break;
            case 'element_combination':
                document.getElementById('elementCombinationMode').style.display = 'block';
                break;
        }
    }

    displayMultipleChoice() {
        const questionElement = document.getElementById('mcQuestion');
        const choicesContainer = document.getElementById('choicesContainer');
        
        // Display the question
        questionElement.textContent = this.currentQuestion.question;
        
        // Clear and populate choices
        choicesContainer.innerHTML = '';
        
        this.currentQuestion.choices.forEach((choice, index) => {
            const choiceBtn = document.createElement('button');
            choiceBtn.className = 'choice-btn';
            choiceBtn.textContent = choice.display;
            choiceBtn.addEventListener('click', () => this.submitMultipleChoice(choice.value, choice.atomic_number));
            choicesContainer.appendChild(choiceBtn);
        });
    }

    displayFillBlanks() {
        const sentenceElement = document.getElementById('fillBlanksSentence');
        sentenceElement.textContent = this.currentQuestion.fill_blanks.sentence;
    }

    displayTrueFalse() {
        const statementElement = document.getElementById('trueFalseStatement');
        statementElement.textContent = this.currentQuestion.true_false.statement;
    }

    async selectElement(atomicNumber) {
        if (!this.gameActive || !this.currentQuestion) return;
        
        const selectedElement = document.querySelector(`[data-atomic-number="${atomicNumber}"]`);
        if (selectedElement.classList.contains('disabled')) return;
        
        selectedElement.classList.add('selected');
        
        try {
            const response = await fetch('/api/check_answer', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    selected_atomic_number: parseInt(atomicNumber),
                    correct_atomic_number: this.currentQuestion.atomic_number
                })
            });
            
            const result = await response.json();
            
            if (result.is_correct) {
                this.score++;
                this.updateScore();
                selectedElement.classList.add('correct');
                this.showFeedback('Correct! Well done!', 'correct');
                
                // Disable all elements temporarily
                document.querySelectorAll('.element').forEach(el => {
                    el.classList.add('disabled');
                });
                
                // Load new question after a delay
                setTimeout(() => {
                    this.loadNewQuestion();
                }, 1500);
                
            } else {
                selectedElement.classList.add('incorrect');
                const correctElement = document.querySelector(`[data-atomic-number="${this.currentQuestion.atomic_number}"]`);
                correctElement.classList.add('correct');
                
                this.showFeedback(
                    `Incorrect! The correct answer was ${result.correct_element.name} (${result.correct_element.symbol})`, 
                    'incorrect'
                );
                
                // Disable all elements temporarily
                document.querySelectorAll('.element').forEach(el => {
                    el.classList.add('disabled');
                });
                
                // Load new question after a delay
                setTimeout(() => {
                    this.loadNewQuestion();
                }, 2500);
            }
            
        } catch (error) {
            console.error('Error checking answer:', error);
        }
    }

    updateScore() {
        document.getElementById('score').textContent = this.score;
    }

    async submitFillBlanks() {
        if (!this.gameActive || !this.currentQuestion) return;
        
        const userAnswer = document.getElementById('fillBlanksInput').value.trim();
        if (!userAnswer) return;
        
        await this.checkAnswer({
            game_mode: this.gameMode,
            user_answer: userAnswer,
            correct_atomic_number: this.currentQuestion.atomic_number
        });
    }

    async submitMultipleChoice(selectedValue, selectedAtomicNumber) {
        if (!this.gameActive || !this.currentQuestion) return;
        
        // Disable all choice buttons temporarily
        document.querySelectorAll('.choice-btn').forEach(btn => {
            btn.disabled = true;
        });
        
        await this.checkAnswer({
            game_mode: this.gameMode,
            selected_value: selectedValue,
            selected_atomic_number: selectedAtomicNumber,
            answer_type: this.currentQuestion.answer_type,
            correct_atomic_number: this.currentQuestion.atomic_number
        });
    }

    async submitTrueFalse(userAnswer) {
        if (!this.gameActive || !this.currentQuestion) return;
        
        // Disable True/False buttons temporarily
        document.getElementById('trueBtn').disabled = true;
        document.getElementById('falseBtn').disabled = true;
        
        await this.checkAnswer({
            game_mode: this.gameMode,
            user_answer: userAnswer,
            correct_atomic_number: this.currentQuestion.atomic_number,
            true_false_data: this.currentQuestion.true_false
        });
    }

    async checkAnswer(answerData) {
        try {
            const response = await fetch('/api/check_answer', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(answerData)
            });
            
            const result = await response.json();
            
            // Track question history
            const questionData = {
                questionNumber: this.currentQuestionNumber,
                question: this.getQuestionText(),
                userAnswer: this.getUserAnswerText(answerData),
                correctAnswer: this.getCorrectAnswerText(),
                isCorrect: result.is_correct
            };
            this.questionHistory.push(questionData);
            
            if (result.is_correct) {
                this.score++;
                this.updateScore();
                this.showFeedback('Correct! Well done!', 'correct');
                
                setTimeout(() => {
                    this.nextQuestion();
                }, 1500);
                
            } else {
                let feedbackMessage = 'Incorrect! ';
                if (result.correct_element) {
                    feedbackMessage += `The correct answer was ${result.correct_element.name} (${result.correct_element.symbol})`;
                }
                this.showFeedback(feedbackMessage, 'incorrect');
                
                setTimeout(() => {
                    this.nextQuestion();
                }, 2500);
            }
            
        } catch (error) {
            console.error('Error checking answer:', error);
        }
    }

    nextQuestion() {
        this.currentQuestionNumber++;
        
        if (this.currentQuestionNumber > this.totalQuestions) {
            this.endGame();
        } else {
            this.updateProgress();
            this.loadNewQuestion();
        }
    }

    getQuestionText() {
        if (this.gameMode === 'multiple_choice') {
            return this.currentQuestion.question;
        } else if (this.gameMode === 'fill_blanks') {
            return this.currentQuestion.fill_blanks.sentence;
        } else if (this.gameMode === 'true_false') {
            return this.currentQuestion.true_false.statement;
        } else {
            return `Find element: ${this.currentQuestion.hints.join(', ')}`;
        }
    }

    getUserAnswerText(answerData) {
        if (this.gameMode === 'periodic_table' || this.gameMode === 'multiple_choice') {
            const element = this.elements[answerData.selected_atomic_number];
            return element ? `${element.name} (${element.symbol})` : 'Unknown';
        } else if (this.gameMode === 'fill_blanks') {
            return answerData.user_answer;
        } else if (this.gameMode === 'true_false') {
            return answerData.user_answer ? 'True' : 'False';
        }
        return 'Unknown';
    }

    getCorrectAnswerText() {
        const element = this.currentQuestion.element;
        return `${element.name} (${element.symbol})`;
    }

    showResults() {
        const resultsSection = document.getElementById('resultsSection');
        resultsSection.style.display = 'block';
        
        // Update final score
        document.getElementById('finalScore').textContent = this.score;
        document.getElementById('finalTotal').textContent = this.totalQuestions;
        
        const percentage = Math.round((this.score / this.totalQuestions) * 100);
        document.getElementById('scorePercentage').textContent = `${percentage}%`;
        
        // Separate correct and incorrect answers
        const correctAnswers = this.questionHistory.filter(q => q.isCorrect);
        const incorrectAnswers = this.questionHistory.filter(q => !q.isCorrect);
        
        // Update counts
        document.getElementById('correctCount').textContent = correctAnswers.length;
        document.getElementById('mistakesCount').textContent = incorrectAnswers.length;
        
        // Display correct answers
        const correctContainer = document.getElementById('correctAnswers');
        correctContainer.innerHTML = '';
        correctAnswers.forEach(answer => {
            const answerDiv = document.createElement('div');
            answerDiv.className = 'answer-item correct';
            answerDiv.innerHTML = `
                <div class="answer-question">Q${answer.questionNumber}: ${answer.question}</div>
                <div class="answer-correct">✓ Your answer: ${answer.userAnswer}</div>
            `;
            correctContainer.appendChild(answerDiv);
        });
        
        // Display mistakes
        const mistakesContainer = document.getElementById('mistakesAnswers');
        mistakesContainer.innerHTML = '';
        incorrectAnswers.forEach(answer => {
            const answerDiv = document.createElement('div');
            answerDiv.className = 'answer-item incorrect';
            answerDiv.innerHTML = `
                <div class="answer-question">Q${answer.questionNumber}: ${answer.question}</div>
                <div class="answer-user">✗ Your answer: ${answer.userAnswer}</div>
                <div class="answer-correct">✓ Correct answer: ${answer.correctAnswer}</div>
            `;
            mistakesContainer.appendChild(answerDiv);
        });
    }

    playAgain() {
        // Play again with same settings
        this.startGame();
    }

    newGame() {
        // Return to setup screen
        document.getElementById('resultsSection').style.display = 'none';
        document.getElementById('gameSetup').style.display = 'block';
        document.getElementById('periodicTable').style.display = 'block';
        
        // Restore game info visibility
        document.querySelector('.game-info').style.display = 'flex';
        
        // Clear question history
        this.questionHistory = [];
    }

    startElementCombinationMode() {
        console.log('Starting element combination mode');
        
        // Hide score and progress for exploration mode
        const gameInfo = document.querySelector('.game-info');
        if (gameInfo) {
            gameInfo.style.display = 'none';
            console.log('Game info hidden');
        }
        
        // Show periodic table
        const periodicTable = document.getElementById('periodicTable');
        if (periodicTable) {
            periodicTable.style.display = 'block';
            console.log('Periodic table shown');
        }
        
        // Initialize element selection
        this.selectedElement1 = null;
        this.selectedElement2 = null;
        
        // Show element combination mode
        this.displayQuestion();
        this.setupPeriodicTableSelection();
        this.clearCombination();
    }

    setupPeriodicTableSelection() {
        // Add click handlers to all periodic table elements
        document.querySelectorAll('.element').forEach(element => {
            element.classList.add('selectable');
            element.addEventListener('click', (e) => this.onElementClick(e));
        });
    }

    onElementClick(event) {
        const element = event.currentTarget;
        const atomicNumber = parseInt(element.dataset.atomicNumber);
        const elementData = this.elements[atomicNumber];
        
        // Don't allow selecting the same element twice
        if (this.selectedElement1 && this.selectedElement1.atomicNumber === atomicNumber) {
            this.showCombinationError('Please select a different element for the second selection.');
            return;
        }
        
        if (this.selectedElement2 && this.selectedElement2.atomicNumber === atomicNumber) {
            this.showCombinationError('Please select a different element for the first selection.');
            return;
        }
        
        // Select the element
        if (!this.selectedElement1) {
            this.selectedElement1 = { atomicNumber, symbol: elementData.symbol, name: elementData.name };
            this.updateElementDisplay(1, elementData);
            element.classList.add('selected-1');
            element.classList.remove('selectable');
        } else if (!this.selectedElement2) {
            this.selectedElement2 = { atomicNumber, symbol: elementData.symbol, name: elementData.name };
            this.updateElementDisplay(2, elementData);
            element.classList.add('selected-2');
            element.classList.remove('selectable');
        } else {
            // Both elements selected, replace the first one
            this.clearElementSelection(1);
            this.selectedElement1 = { atomicNumber, symbol: elementData.symbol, name: elementData.name };
            this.updateElementDisplay(1, elementData);
            element.classList.add('selected-1');
            element.classList.remove('selectable');
        }
        
        // Hide any previous results
        document.getElementById('combinationResult').style.display = 'none';
        document.getElementById('combinationError').style.display = 'none';
    }

    updateElementDisplay(elementNumber, elementData) {
        const selectedElement = document.getElementById(`selectedElement${elementNumber}`);
        const selectedValue = document.getElementById(`element${elementNumber}Value`);
        
        selectedElement.classList.add('selected');
        selectedValue.innerHTML = `
            <div class="element-info">
                <div class="element-symbol-large">${elementData.symbol}</div>
                <div class="element-name">${elementData.name}</div>
                <div class="element-number">Atomic Number: ${elementData.atomicNumber}</div>
            </div>
        `;
    }

    clearElementSelection(elementNumber) {
        const selectedElement = document.getElementById(`selectedElement${elementNumber}`);
        const selectedValue = document.getElementById(`element${elementNumber}Value`);
        
        selectedElement.classList.remove('selected');
        selectedValue.textContent = 'Click an element...';
        
        // Remove visual selection from periodic table
        if (elementNumber === 1 && this.selectedElement1) {
            const element = document.querySelector(`[data-atomic-number="${this.selectedElement1.atomicNumber}"]`);
            if (element) {
                element.classList.remove('selected-1');
                element.classList.add('selectable');
            }
            this.selectedElement1 = null;
        } else if (elementNumber === 2 && this.selectedElement2) {
            const element = document.querySelector(`[data-atomic-number="${this.selectedElement2.atomicNumber}"]`);
            if (element) {
                element.classList.remove('selected-2');
                element.classList.add('selectable');
            }
            this.selectedElement2 = null;
        }
    }

    onGameModeChange() {
        const selectedMode = document.querySelector('input[name="gameMode"]:checked').value;
        const difficultySection = document.getElementById('difficultySection');
        
        console.log('Game mode changed to:', selectedMode);
        
        if (selectedMode === 'element_combination') {
            if (difficultySection) {
                difficultySection.style.display = 'none';
                console.log('Difficulty section hidden');
            }
        } else {
            if (difficultySection) {
                difficultySection.style.display = 'block';
                console.log('Difficulty section shown');
            }
        }
    }

    onElementSelectionChange() {
        // Hide any previous results or errors
        document.getElementById('combinationResult').style.display = 'none';
        document.getElementById('combinationError').style.display = 'none';
    }

    async combineElements() {
        if (!this.selectedElement1 || !this.selectedElement2) {
            this.showCombinationError('Please select two elements from the periodic table to combine.');
            return;
        }
        
        try {
            // Show animation first
            this.showCombinationAnimation(this.selectedElement1.symbol, this.selectedElement2.symbol);
            
            // Then check the combination
            const response = await fetch('/api/combine_elements', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    element1: this.selectedElement1.symbol,
                    element2: this.selectedElement2.symbol
                })
            });
            
            const result = await response.json();
            
            // Wait for animation to complete before showing result
            setTimeout(() => {
                if (result.success) {
                    this.showCombinationResult(result.compound);
                } else {
                    this.showCombinationError(result.message);
                }
            }, 2500);
            
        } catch (error) {
            console.error('Error combining elements:', error);
            setTimeout(() => {
                this.showCombinationError('An error occurred while combining elements. Please try again.');
            }, 2500);
        }
    }

    showCombinationResult(compound) {
        const resultDiv = document.getElementById('combinationResult');
        const errorDiv = document.getElementById('combinationError');
        
        // Hide error
        errorDiv.style.display = 'none';
        
        // Update result content
        document.getElementById('compoundName').textContent = compound.name;
        document.getElementById('compoundFormula').textContent = compound.formula;
        document.getElementById('compoundDefinition').textContent = compound.definition;
        document.getElementById('compoundOrigin').textContent = compound.origin;
        document.getElementById('compoundFunFact').textContent = compound.fun_fact;
        
        // Show result
        resultDiv.style.display = 'block';
        
        // Scroll to result
        resultDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    showCombinationError(message) {
        const resultDiv = document.getElementById('combinationResult');
        const errorDiv = document.getElementById('combinationError');
        
        // Hide result
        resultDiv.style.display = 'none';
        
        // Update error message
        document.getElementById('errorMessage').textContent = message;
        
        // Show error
        errorDiv.style.display = 'block';
        
        // Scroll to error
        errorDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    showCombinationAnimation(element1, element2) {
        const animationDiv = document.getElementById('combinationAnimation');
        const element1Symbol = document.getElementById('element1Symbol');
        const element2Symbol = document.getElementById('element2Symbol');
        const compoundFormula = document.getElementById('compoundFormulaAnim');
        
        // Hide previous results and errors
        document.getElementById('combinationResult').style.display = 'none';
        document.getElementById('combinationError').style.display = 'none';
        
        // Set element symbols
        element1Symbol.textContent = element1;
        element2Symbol.textContent = element2;
        
        // Show animation
        animationDiv.style.display = 'block';
        animationDiv.classList.add('showing');
        
        // Hide compound formula initially
        compoundFormula.textContent = '?';
        
        // After 2 seconds, show the compound formula
        setTimeout(() => {
            compoundFormula.textContent = element1 + element2;
        }, 2000);
        
        // Remove animation class after completion
        setTimeout(() => {
            animationDiv.classList.remove('showing');
        }, 3000);
    }

    clearCombination() {
        // Clear element selections
        this.clearElementSelection(1);
        this.clearElementSelection(2);
        
        // Hide results and errors
        document.getElementById('combinationResult').style.display = 'none';
        document.getElementById('combinationError').style.display = 'none';
        document.getElementById('combinationAnimation').style.display = 'none';
        document.getElementById('combinationAnimation').classList.remove('showing');
    }

    showFeedback(message, type) {
        const feedbackDiv = document.getElementById('feedback');
        feedbackDiv.textContent = message;
        feedbackDiv.className = `feedback ${type}`;
    }
}

// Initialize the game when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new PeriodicTableGame();
});
