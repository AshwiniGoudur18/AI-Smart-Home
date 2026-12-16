async function calculateUsage() {

    let appliance = document.getElementById("appliance").value;
    let watt = Number(document.getElementById("watt").value);
    let hours = Number(document.getElementById("hours").value);
    let rate = Number(document.getElementById("rate").value);

    if (
        !Number.isFinite(watt) || watt <= 0 ||
        !Number.isFinite(hours) || hours <= 0 || hours > 24 ||
        !Number.isFinite(rate) || rate <= 0
    ) {
        alert("Please enter valid values");
        return;
    }

    try {
        let response = await fetch("/calculate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                appliance: appliance,
                watt: watt,
                hours: hours,
                rate: rate
            })
        });

        if (!response.ok) {
            throw new Error("Server returned an error");
        }

        let data = await response.json();

        document.getElementById("result").innerHTML =
            "Appliance: " + appliance +
            "<br>Daily Units: " + data.daily_units.toFixed(2) +
            "<br>Monthly Units: " + data.monthly_units.toFixed(2) +
            "<br>Monthly Bill: ₹" + data.monthly_bill.toFixed(2);

    } catch (error) {
        alert("Something went wrong. Please try again.");
    }
}

function openCard(id) {
    document.getElementById(id).style.display = "flex";
}

function closeCard(id) {
    document.getElementById(id).style.display = "none";
}

document.addEventListener("click", function (event) {
    if (event.target.classList && event.target.classList.contains("popup")) {
        event.target.style.display = "none";
    }
});

document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
        document.querySelectorAll(".popup").forEach(function (popup) {
            popup.style.display = "none";
        });
    }
});