function predictPrice() {

    let crop = document.getElementById("crop").value;
    let season = document.getElementById("season").value;
    let demand = document.getElementById("demand").value;
    let supply = document.getElementById("supply").value;

    if (demand === "" || supply === "") {
        alert("Please enter all values!");
        return;
    }

    // 🔹 Prediction API
    fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            crop: crop,
            season: season,
            demand: demand,
            supply: supply
        })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerText =
            "💰 Predicted Price: ₹" + data.price;
    });

    // 🔹 Graph API
    fetch("http://127.0.0.1:5000/graph-data")
    .then(res => res.json())
    .then(graph => {

        // -------- Demand Graph --------
        new Chart(document.getElementById("demandChart"), {
            type: "scatter",
            data: {
                datasets: [{
                    label: "Price vs Demand",
                    data: graph.demand.map((d, i) => ({
                        x: d,
                        y: graph.price[i]
                    }))
                }]
            }
        });

        // -------- Supply Graph --------
        new Chart(document.getElementById("supplyChart"), {
            type: "scatter",
            data: {
                datasets: [{
                    label: "Price vs Supply",
                    data: graph.supply.map((s, i) => ({
                        x: s,
                        y: graph.price[i]
                    }))
                }]
            }
        });

    });
}