function checkEligibility() {
    const age = document.getElementById("age").value;
    const days = document.getElementById("days").value;
  
    fetch("http://127.0.0.1:8000/predict-eligibility", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        age: parseInt(age),
        gender: "Male",
        blood_type: "O+",
        donation_count: 2,
        days_since_last_donation: parseInt(days)
      })
    })
    .then(res => res.json())
    .then(data => {
        const result = document.getElementById("eligibilityResult");

if (data.eligible) {
  result.innerText = "Eligible to Donate";
  result.className = "result success";
} else {
  result.innerText = "Not Eligible";
  result.className = "result error";
}
  
    });
  }
  
  function getForecast() {
    fetch("http://127.0.0.1:8000/predict-demand")
      .then(res => res.json())
      
      .then(data => {
        document.getElementById("forecastResult").innerText =
        "Predicted Blood Demand: " + data.forecasted_demand;
        document.getElementById("forecastResult").className = "result success";

      });
  }
  