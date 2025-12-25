document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("availability-form");
    const dateInput = document.getElementById("date-input");

    const loadingEl = document.getElementById("loading");
    const resultEl = document.getElementById("result");
    const availabilityMsgEl = document.getElementById("availability-message");

    const eventsWrapperEl = document.getElementById("events-wrapper");
    const eventsListEl = document.getElementById("events-list");

    const errorEl = document.getElementById("error");

    form.addEventListener("submit", async (e) => {
        e.preventDefault();
        const date = dateInput.value;

        // Basic validation
        if (!date) {
            showError("Please select a date.");
            return;
        }

        clearUI();
        showLoading(true);

        // setTimeout(formatDate, 5000)

        try {
            // Query parameter: ?date=YYYY-MM-DD
            // const response = await fetch(`/api/check-availability/?date=${encodeURIComponent(date)}`, {
            //     method: "GET",
            //     headers: {
            //         "Accept": "application/json"
            //     }
            // });

            const response = await fetch('https://google.com', {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                }
            });


            if (!response.ok) {
                throw new Error(`Request failed with status ${response.status}`);
            }

            const data = await response.json();
            renderResult(date, data);
        } catch (err) {
            console.error(err);
            showError("Something went wrong while checking availability. Please try again.");
        } finally {
            showLoading(false);
        }
    });

    function showLoading(isLoading) {
        loadingEl.classList.toggle("hidden", !isLoading);
    }

    function clearUI() {
        errorEl.classList.add("hidden");
        errorEl.textContent = "";

        resultEl.classList.add("hidden");
        resultEl.classList.remove("available", "unavailable");

        availabilityMsgEl.textContent = "";

        eventsWrapperEl.classList.add("hidden");
        eventsListEl.innerHTML = "";
    }

    function showError(message) {
        errorEl.textContent = message;
        errorEl.classList.remove("hidden");
    }

    function renderResult(date, data) {
        const isAvailable = Boolean(data.available);
        const events = Array.isArray(data.events) ? data.events : [];

        resultEl.classList.remove("hidden");
        resultEl.classList.add(isAvailable ? "available" : "unavailable");

        if (isAvailable) {
            availabilityMsgEl.textContent = `The date ${formatDate(date)} is available.`;
        } else {
            availabilityMsgEl.textContent = `The date ${formatDate(date)} is not available.`;
        }

        if (events.length > 0) {
            eventsWrapperEl.classList.remove("hidden");
            eventsListEl.innerHTML = "";

            events.forEach((event) => {
                const li = document.createElement("li");

                const title = document.createElement("span");
                title.className = "event-title";
                title.textContent = event.summary || "Untitled event";

                const time = document.createElement("span");
                time.className = "event-time";
                time.textContent = formatEventTime(event.start, event.end);

                li.appendChild(title);
                li.appendChild(time);
                eventsListEl.appendChild(li);
            });
        }
    }

    function formatDate(dateStr) {
        // dateStr = "YYYY-MM-DD"
        const d = new Date(dateStr);
        if (isNaN(d.getTime())) return dateStr;
        return d.toLocaleDateString(undefined, {
            year: "numeric",
            month: "short",
            day: "numeric"
        });
    }

    function formatEventTime(startISO, endISO) {
        const start = new Date(startISO);
        const end = new Date(endISO);

        if (isNaN(start.getTime()) || isNaN(end.getTime())) {
            return "";
        }

        const timeOptions = {
            hour: "numeric",
            minute: "2-digit"
        };

        const startStr = start.toLocaleTimeString(undefined, timeOptions);
        const endStr = end.toLocaleTimeString(undefined, timeOptions);

        return `${startStr} – ${endStr}`;
    }
});
