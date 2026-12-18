# Are you a Maths Wizard? :1234:

This is a maths quiz challenge for anyone made using Python functions and modular programming. 

## Requirements 
Table 1 below summarises the functional requirements.

| ID | Requirement |
| --- | --- |
| FR01 | Display maths questions. |
| FR02 | Accept user answers. |
| FR03 | Check answers. |
| FR04 | Provide feedback. |
| FR05 | Display the final score. |

*Table 1. Functional requirements*

## How the code works 

### Files
| File | Purpose | 
| --- | --- |
| `main.py` | Starts the Quiz. |
| `quiz.py` | Holds the questions and answers. | 
| `Que.png` | Screenshot of the quiz, used in this README. |

### Functions
| Function | Does |  Takes in | Gives back |
| --- | --- | --- | --- |  
| `get_questions()` | provides the maths questions | Nothing | A list of 3 questions, each paired with its correct answer. |
| `check_answer()`| checks answer | answer, correct_answer. | True if correct, False if not. | 
| `get_feedback()` | Chooses the feedback message.| is_correct | If correct returns "Great Job, You Are Right!". If incorrect returns "Please Try Again". |
| `calculate_score()` | calculates score | results | Number of correct answers. |


## How To Run It
Run py main.py in terminal
then answer the maths questions

## How To Play
1. The maths question appears
2. User attempts to answer
3. Terminal will let you know if you have answered the question correctly
4. At the end, Terminal will display user score out of three.

![The quiz running](Que.png)


### Program Flow
1. Asks user maths question.
2. User answers.
3. Returns feedback.
4. calculates user score out of three.

### Handling wrong input
If the user types a letter instead of a number, the program will see the answer as incorrect and it will say, please try again

## Author
Omba Liwanda - written                  with Python 3.14