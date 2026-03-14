async function predictSentiment(){

let review = document.getElementById("review").value;

let response = await fetch("http://127.0.0.1:5000/predict",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
review:review
})
});

let data = await response.json();

document.getElementById("result").innerText =
"Sentiment: " + data.sentiment;

}