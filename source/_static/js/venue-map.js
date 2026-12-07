// Initialises every <div class="gcc-venue-map" data-...> produced by the venue-map directive.
document.addEventListener('DOMContentLoaded', function () {
  var copyIcon = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';

  function esc(s) {
    var d = document.createElement('div');
    d.textContent = s;
    return d.innerHTML;
  }

  document.querySelectorAll('.gcc-venue-map').forEach(function (el) {
    var venue = {
      name: el.dataset.name,
      address: el.dataset.address,
      lat: parseFloat(el.dataset.lat),
      lon: parseFloat(el.dataset.lon),
      zoom: parseInt(el.dataset.zoom, 10) || 16,
    };

    var map = L.map(el, { dragging: !L.Browser.mobile }).setView([venue.lat, venue.lon], venue.zoom);

    var streets = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    }).addTo(map);
    var satellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
      maxZoom: 19,
      attribution: 'Tiles &copy; Esri — Source: Esri, Maxar, Earthstar Geographics',
    });
    L.control.layers({ 'Map': streets, 'Satellite': satellite }).addTo(map);

    var popup = document.createElement('div');
    popup.innerHTML =
      '<b>' + esc(venue.name) + '</b><br>' + esc(venue.address) +
      '<button type="button" class="grd-copy" title="Copy address" aria-label="Copy address">' + copyIcon + '</button><br>' +
      '<a target="_blank" href="https://www.google.com/maps/dir/?api=1&destination=' + venue.lat + ',' + venue.lon + '">' +
      'Get directions (Google Maps)</a>';

    var button = popup.querySelector('.grd-copy');
    button.addEventListener('click', function () {
      navigator.clipboard.writeText(venue.address);
      button.textContent = '✓';
      setTimeout(function () { button.innerHTML = copyIcon; }, 1500);
    });

    var marker = L.marker([venue.lat, venue.lon]).addTo(map).bindPopup(popup);
    if (window.innerWidth > 600) marker.openPopup();
  });
});
