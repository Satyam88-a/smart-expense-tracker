document.addEventListener("DOMContentLoaded", function () {
    // Read chart data safely from the page
    function readChartData(elementId) {
        const element = document.getElementById(elementId);

        if (!element) {
            return [];
        }

        try {
            return JSON.parse(element.textContent);
        } catch (error) {
            console.error("Unable to read chart data:", error);
            return [];
        }
    }

    // Monthly income and expense chart
    const monthlyCanvas = document.getElementById("monthlyChart");

    if (monthlyCanvas && typeof Chart !== "undefined") {
        const monthlyData = readChartData("monthlyData");

        if (monthlyData.length > 0) {
            new Chart(monthlyCanvas, {
                type: "bar",
                data: {
                    labels: monthlyData.map(item => item.month),
                    datasets: [
                        {
                            label: "Income",
                            data: monthlyData.map(item => item.income),
                            backgroundColor: "#198754"
                        },
                        {
                            label: "Expenses",
                            data: monthlyData.map(item => item.expense),
                            backgroundColor: "#dc3545"
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    scales: {
                        y: {
                            beginAtZero: true
                        }
                    }
                }
            });
        }
    }

    // Expense category chart
    const categoryCanvas = document.getElementById("categoryChart");

    if (categoryCanvas && typeof Chart !== "undefined") {
        const categoryData = readChartData("categoryData");

        if (categoryData.length > 0) {
            new Chart(categoryCanvas, {
                type: "doughnut",
                data: {
                    labels: categoryData.map(item => item.category),
                    datasets: [
                        {
                            data: categoryData.map(item => item.total),
                            backgroundColor: [
                                "#0d6efd",
                                "#198754",
                                "#ffc107",
                                "#dc3545",
                                "#6f42c1",
                                "#fd7e14",
                                "#20c997",
                                "#6c757d"
                            ]
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    plugins: {
                        legend: {
                            position: "bottom"
                        }
                    }
                }
            });
        }
    }

    // Set today's date as default when a date input is empty
    const dateInput = document.getElementById("date");

    if (dateInput && !dateInput.value) {
        dateInput.value = new Date().toISOString().split("T")[0];
    }
});
