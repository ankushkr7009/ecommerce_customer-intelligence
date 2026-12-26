
const form = document.getElementById("predictionForm");

const frequencyInput = document.getElementById("frequency");
const monetaryInput = document.getElementById("monetary");

const predictButton = document.getElementById("predictButton");
const buttonText = document.getElementById("buttonText");

const emptyState = document.getElementById("emptyState");
const resultContent = document.getElementById("resultContent");
const errorMessage = document.getElementById("errorMessage");

const churnStatus = document.getElementById("churnStatus");
const probabilityValue = document.getElementById("probabilityValue");
const predictionClass = document.getElementById("predictionClass");

const progressFill = document.getElementById("progressFill");
const statusBox = document.getElementById("statusBox");
const statusIcon = document.getElementById("statusIcon");
const resultMessage = document.getElementById("resultMessage");


form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const frequency = Number(frequencyInput.value);
    const monetary = Number(monetaryInput.value);

    if (
        !Number.isFinite(frequency) ||
        !Number.isFinite(monetary) ||
        frequency < 0 ||
        monetary < 0
    ) {
        showError("Please enter valid non-negative values.");
        return;
    }

    predictButton.disabled = true;
    buttonText.textContent = "Analyzing Customer...";

    errorMessage.hidden = true;
    emptyState.hidden = false;
    resultContent.hidden = true;

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                Frequency: frequency,
                Monetary: monetary
            })

        });


        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Prediction failed.");
        }

        displayResult(result);

    }

    catch(error) {

        showError(error.message);

    }

    finally {

        predictButton.disabled = false;
        buttonText.textContent = "Predict Customer Churn";

    }

});


function displayResult(result) {

    emptyState.hidden = true;
    errorMessage.hidden = true;
    resultContent.hidden = false;

    const probability = result.churn_probability * 100;

    const isChurn = result.prediction === 1;

    churnStatus.textContent = result.churn_status;

    probabilityValue.textContent =
        probability.toFixed(2) + "%";

    predictionClass.textContent = result.prediction;

    progressFill.style.width = probability + "%";

    if (isChurn) {

        statusBox.classList.add("churn");
        progressFill.classList.add("churn");

        statusIcon.textContent = "●";

        resultMessage.textContent =
            "The model classifies this customer as likely to churn. Consider reviewing their engagement and retention opportunities.";

    }

    else {

        statusBox.classList.remove("churn");
        progressFill.classList.remove("churn");

        statusIcon.textContent = "●";

        resultMessage.textContent =
            "The model classifies this customer as Active. Continue monitoring their purchasing behavior.";

    }

}


function showError(message) {

    emptyState.hidden = true;
    resultContent.hidden = true;

    errorMessage.hidden = false;
    errorMessage.textContent = message;

}
