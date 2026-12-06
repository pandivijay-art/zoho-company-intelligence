(function () {
  function readData(id) {
    const node = document.getElementById(id);
    if (!node) return null;
    try { return JSON.parse(node.textContent); } catch (error) { return null; }
  }

  function makeChart(canvasId, data, label) {
    const canvas = document.getElementById(canvasId);
    if (!canvas || !data || !data.labels || !data.labels.length) return;
    new Chart(canvas, {
      type: "bar",
      data: {
        labels: data.labels,
        datasets: [{
          label: label,
          data: data.values,
          backgroundColor: "#2d9274",
          borderRadius: 7,
          maxBarThickness: 42
        }]
      },
      options: {
        responsive: true,
        plugins: { legend: { display: false } },
        scales: {
          y: { beginAtZero: true, ticks: { precision: 0 } },
          x: { ticks: { maxRotation: 35, minRotation: 0 } }
        }
      }
    });
  }

  makeChart("leadershipChart", readData("leadership-data"), "Records");
  makeChart("locationChart", readData("location-data"), "Records");
})();
