document.addEventListener("DOMContentLoaded", () => {
    // Tab switching logic
    window.openTab = function(evt, tabName) {
        const tabcontent = document.getElementsByClassName("tabcontent");
        for (let i = 0; i < tabcontent.length; i++) {
            tabcontent[i].style.display = "none";
        }

        const tablinks = document.getElementsByClassName("tablink");
        for (let i = 0; i < tablinks.length; i++) {
            tablinks[i].className = tablinks[i].className.replace(" active", "");
        }

        document.getElementById(tabName).style.display = "block";
        evt.currentTarget.className += " active";
    }

    // Input and button elements
    const gstinInput = document.getElementById("gstinInput");
    const fetchGstinButton = document.getElementById("fetchGstinButton");
    const companyInput = document.getElementById("companyInput");
    const fetchCompanyButton = document.getElementById("fetchCompanyButton");
    const mobileInput = document.getElementById("mobileInput");
    const fetchMobileButton = document.getElementById("fetchMobileButton");
    const nameInput = document.getElementById("nameInput");
    const fetchNameButton = document.getElementById("fetchNameButton");
    const resultsDiv = document.getElementById("results");

    // Event listeners
    fetchGstinButton.addEventListener("click", () => {
        const gstin = gstinInput.value.trim();
        if (gstin) {
            fetchData("/api/gstin/details", { gstin: gstin });
        } else {
            alert("Please enter a GSTIN.");
        }
    });

    fetchCompanyButton.addEventListener("click", () => {
        const companyId = companyInput.value.trim();
        if (companyId) {
            fetchData("/api/company/details", { company_id: companyId });
        } else {
            alert("Please enter a Company ID.");
        }
    });

    fetchMobileButton.addEventListener("click", () => {
        const mobileNumber = mobileInput.value.trim();
        if (mobileNumber) {
            fetchData("/api/gstin/by-mobile", { mobile_number: mobileNumber });
        } else {
            alert("Please enter a Mobile Number.");
        }
    });

    fetchNameButton.addEventListener("click", () => {
        const companyName = nameInput.value.trim();
        if (companyName) {
            fetchData("/api/gstin/by-name", { company_name: companyName });
        } else {
            alert("Please enter a Company Name.");
        }
    });

    // Generic fetch function
    async function fetchData(url, body) {
        resultsDiv.classList.remove("hidden");
        resultsDiv.classList.remove("error");
        resultsDiv.textContent = "Fetching details...";

        try {
            const response = await fetch(url, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify(body),
            });

            const data = await response.json();

            if (!response.ok) {
                const errorMessage = data.error || `HTTP error! status: ${response.status}`;
                throw new Error(errorMessage);
            }
            
            resultsDiv.textContent = JSON.stringify(data, null, 2);

        } catch (error) {
            resultsDiv.classList.add("error");
            resultsDiv.textContent = `Error: ${error.message}`;
            console.error("Fetch error:", error);
        }
    }
});
