(function (d, s, id) {
    var js, fjs = d.getElementsByTagName(s)[0];
    if (d.getElementById(id)) return;
    js = d.createElement(s);
    js.id = id;
    js.src = 'https://eu-football.info/_fixtures.php/embed/embed.js?v=arrv';
    fjs.parentNode.insertBefore(js, fjs);
}(document, 'script', 'skysports-jssdk'));