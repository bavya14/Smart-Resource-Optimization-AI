async function analyzeResources() {
    const cpu = document.getElementById("cpu").value;
    const memory = document.getElementById("memory").value;
    const network = document.getElementById("network").value;
    const vmCount = document.getElementById("vm_count").value;

    if (cpu === "" || memory === "" || network === "" || vmCount === "") {
        alert("Please enter all cloud resource values.");
        return;
    }

    const result = document.getElementById("result");

    result.innerHTML = `
        <div class="waiting">
            <div class="robot">🤖</div>
            <p>AI is analyzing cloud resources...</p>
        </div>
    `;

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                cpu: cpu,
                memory: memory,
                network: network,
                vm_count: vmCount
            })
        });

        const data = await response.json();

        if (!data.success) {
            throw new Error(data.error || "Prediction failed");
        }

        let icon = "🤖";
        let className = "maintain";

        if (data.recommendation === "Scale Up") {
            icon = "⬆️";
            className = "scale-up";
        } else if (data.recommendation === "Scale Down") {
            icon = "⬇️";
            className = "scale-down";
        }

        result.innerHTML = `
            <div class="result-box">
                <div class="result-icon">${icon}</div>
                <div class="recommendation ${className}">
                    ${data.recommendation}
                </div>
                <p class="result-message">${data.message}</p>
            </div>
        `;
    } catch (error) {
        result.innerHTML = `
            <div class="waiting">
                <div class="robot">❌</div>
                <p>Error: ${error.message}</p>
            </div>
        `;
    }
}
