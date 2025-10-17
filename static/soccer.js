document.getElementById('predictButton').addEventListener('click', function() {
    var homeTeam = document.getElementById('home_team').value;
    var awayTeam = document.getElementById('away_team').value;
    var homeTeamRank = document.getElementById('home_team_rank').value;
    var awayTeamRank = document.getElementById('away_team_rank').value;
    var homeTeamRankChange = document.getElementById('home_team_rank_change').value;
    var awayTeamRankChange = document.getElementById('away_team_rank_change').value;
    var tournamentFriendly = document.getElementById('tournament_friendly').value;
    var tournamentFIFA = document.getElementById('tournament_fifa_wc_qualification').value;
    var tournamentOther = document.getElementById('tournament_other').value;

    // Now you can use this data to perform further actions, such as sending it to the server for prediction
});
