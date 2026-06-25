async function predictCrop(){
    let soil = document.getElementById("soil").value
    let village = document.getElementById("village").value
    let season = document.getElementById("season").value
    let water = document.getElementById("water").value

    document.querySelector("button").innerHTML = "Analyzing..."

    try {
        let response = await fetch("/predict", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({soil, village, season, water})
        })

        let data = await response.json()
        
        if (data.error) {
            alert("Error: " + data.error)
            document.querySelector("button").innerHTML = "Predict Best Crops"
            return
        }
        
        localStorage.setItem("crops", JSON.stringify(data.crops))
        window.location.href = "/results.html"
        
    } catch (error) {
        alert("Network error: " + error)
    }
    
    document.querySelector("button").innerHTML = "Predict Best Crops"
}