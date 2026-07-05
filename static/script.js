let tempData = [], cpuData = [], memData = [], netData = [], labels = [];

const ctx = document.getElementById('chart').getContext('2d');
const chart = new Chart(ctx, {
    type: 'line',
    data: {
        labels: labels,
        datasets: [
            { label: 'Temperature', data: tempData, borderColor: 'red', fill: false },
            { label: 'CPU Usage', data: cpuData, borderColor: 'blue', fill: false },
            { label: 'Memory Usage', data: memData, borderColor: 'green', fill: false },
            { label: 'Network Traffic', data: netData, borderColor: 'orange', fill: false }
        ]
    },
    options: { responsive: true, maintainAspectRatio: false }
});

async function simulate() {
    const res = await fetch('/simulate', { method: 'POST' });
    const data = await res.json();

    // Update metrics
    document.getElementById('tempVal').innerText = data.temperature;
    document.getElementById('cpuVal').innerText = data.cpu_usage;
    document.getElementById('memVal').innerText = data.memory_usage;
    document.getElementById('netVal').innerText = data.network_traffic;
    document.getElementById('statusVal').innerText = data.status;

    // Update chart
    const now = new Date().toLocaleTimeString();
    labels.push(now);
    tempData.push(data.temperature);
    cpuData.push(data.cpu_usage);
    memData.push(data.memory_usage);
    netData.push(data.network_traffic);
    if(labels.length>20){
        labels.shift(); tempData.shift(); cpuData.shift(); memData.shift(); netData.shift();
    }
    chart.update();

    // Update alerts
    const alertList = document.getElementById('alertsList');
    if(data.status === "Anomaly"){
        const li = document.createElement('li');
        li.innerText = `${now} | Temp:${data.temperature}°C CPU:${data.cpu_usage}% Mem:${data.memory_usage}% Net:${data.network_traffic}`;
        alertList.prepend(li);
        if(alertList.children.length>10) alertList.removeChild(alertList.lastChild);
    }
}

document.getElementById('simulateBtn').addEventListener('click', simulate);
