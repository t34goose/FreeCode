const qnList = [
    {
        question:"What will the following code output?\n<code>if 2>1: print(\"Hello World\")</code>",
        options:["\"Hello World\"","SyntaxError, 2>1 is invalid.","IndentationError, missing indentation","True"],
        answer:2
    },
    {
        question:"Which of the following is not a valid condition for integers a and b?",
        options:["<code>a==b</code>","<code>a>=b</code>","<code>a=&lt;b</code>","<code>a!=b</code>"],
        answer:2
    },
    {
        question:"What will the following code output?\n<code>if 10!=9:\n\tprint(\"Hello World\")</code>",
        options:["False","\"Hello World\"","SyntaxError; 10!=9 is invalid","True"],
        answer:1
    },
    {
        question:"Which of the following is not a valid condition for strings a and b?",
        options:["<code>a==b</code>","<code>a>b</code>","<code>a!=b</code>","<code>a=b</code>"],
        answer:3
    },
    {
        question:"What will the following code output?\n<code>a=\"Hello\"\nb=\"World\"\nprint(a==b)</code>",
        options:["False","True","SyntaxError; print(a==b) is invalid","SyntaxError; a==b is invalid"],
        answer:0
    }
];
let score = 0;
let qnNum = 0;
const scoreElem = document.getElementById('score');
const questionElem = document.querySelector('.question');
const optionElem = document.querySelector('.optionList');
const resultElem = document.querySelector('.result');
const restartElem = document.querySelector('.restart');
function getQn(qnNum){
    if(qnNum>=qnList.length){
        endQuiz();
        return;
    }
    questionElem.innerHTML=qnList[qnNum].question;
    optionElem.innerHTML='';
    for(let opt in qnList[qnNum].options){
        const bttn = document.createElement('button');
        bttn.classList.add('option');
        bttn.innerHTML = qnList[qnNum].options[opt];
        bttn.onclick = () => checkAns(opt);
        optionElem.appendChild(bttn);
        optionElem.appendChild(document.createElement('br'));
    }
}
function checkAns(opt){
    if(opt==qnList[qnNum].answer){
        score++;
        scoreElem.textContent=score;
    }
    qnNum++;
    getQn(qnNum);
}
function endQuiz(){
    scoreElem.textContent=score;
    restartElem.style.display = 'block';
    questionElem.style.display = 'none';
    optionElem.style.display = 'none';
}
restartElem.addEventListener("click",()=>{
    score=0;
    qnNum=0;
    scoreElem.textContent=score;
    restartElem.style.display = 'none';
    questionElem.style.display = 'block';
    optionElem.style.display = 'flex';
    getQn(qnNum);
});

restartElem.style.display = 'none';
getQn(qnNum);
