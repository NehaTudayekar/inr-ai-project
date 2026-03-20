const BACKEND_URL = "https://your-render-url.onrender.com/predict"; // change later

async function predict() {
    const data = {
        age: document.getElementById("age").value,
        gender: document.getElementById("gender").value,
        previous_inr: document.getElementById("previous_inr").value,
        current_inr: document.getElementById("current_inr").value,
        previous_dose: document.getElementById("previous_dose").value
    };

    try {
        const res = await fetch(BACKEND_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await res.json();

        if (result.error) {
            document.getElementById("result").innerText = result.error;
        } else {
            document.getElementById("result").innerText =
                "Daily Dose: " + result.daily_dose +
                "\nWeekly: " + result.weekly_dose.join(", ");
        }

    } catch (error) {
        document.getElementById("result").innerText =
            "Error connecting to backend";
    }
}