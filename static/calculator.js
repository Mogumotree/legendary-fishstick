function calculateWin() {
    var stake = parseFloat(document.getElementById('stake').value);
    var odds = parseFloat(document.getElementById('odds').value);
    
    if (!isNaN(stake) && !isNaN(odds)) {
        var win = stake * odds;
        var riskAssessment = assessRisk(stake, odds);
        document.getElementById('output').innerText = "Your possible win is: " + win.toFixed(2) + "\nRisk assessment: " + riskAssessment;
    } else {
        document.getElementById('output').innerText = "Please enter valid numbers for stake and odds.";
    }
}

function assessRisk(stake, odds) {
    // Convert stake and odds to numbers
    stake = parseFloat(stake);
    odds = parseFloat(odds);

    // Check if stake and odds are valid numbers
    if (isNaN(stake) || isNaN(odds)) {
        return "Please enter valid numbers for stake and odds.";
    }

    // Calculate potential loss
    var potentialLoss = stake;

    // Calculate potential win
    var potentialWin = stake * odds;

    // Calculate risk ratio (potential loss / potential win)
    var riskRatio = potentialLoss / potentialWin;

    // Return risk assessment
    if (riskRatio < 0.5) {
        return "Low risk";
    } else if (riskRatio < 1) {
        return "Medium risk";
    } else {
        return "High risk";
    }
}
