Programme
============

During the midterm event, teams will present the progress of their teamwork thus far. 
The teams will also draft a project plan for the rest of the camp.
..
    .. admonition:: Group's presentations!

            - Find the presentation of the groups in *Materials & Info* section here:

..            .. button-link:: tabs/materials/mid_term_presentations.html
                    :color: primary
                    :shadow:
                    :align: center

                    👉 Online presentations
..
    .. admonition:: Confirmation!

            - You can confirm your participation using the next form:

..            .. button-link:: https://docs.google.com/forms/d/e/1FAIpQLSev0BpWInUDxThUICMVLvb00EBnmvAnTmqALwGXwEKXeQHtzA/viewform
                    :color: primary
                    :shadow:
                    :align: center

                    👉 Registration form!



Detailed schedule
------------------
Refresh this website with *Ctrl + F5* for new updates.

The detailed schedule will be available closer to the event.


Venues' location
===========================

Both Midterm event days will be held at Axelia II at Turku Startup Hub (Agricolankatu 4, 20520 Turku) in Turku.

.. raw:: html

   <hr>

   <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
   <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

   <style>
     #grd-venue-map {
       height: 450px; max-width: 700px; border: 1px solid #ccc;
       position: relative; z-index: 0;
     }
     @media (max-width: 480px) { #grd-venue-map { height: 320px; } }
     .grd-copy { cursor: pointer; padding: 2px 4px; margin-left: 4px; vertical-align: middle; color: #555; }
     .grd-copy svg { pointer-events: none; }
   </style>

   <div id="grd-venue-map"></div>

   <script>
     // Edit venue here
     var venue = {
       name: 'Axelia II, Turku Startup Hub',
       address: 'Agricolankatu 4, 20520 Turku',
       lat: 60.4520,
       lon: 22.2960,
     };

     var map = L.map('grd-venue-map', { dragging: !L.Browser.mobile }).setView([venue.lat, venue.lon], 16);

     var streets = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
       maxZoom: 19,
       attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
     }).addTo(map);
     var satellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
       maxZoom: 19,
       attribution: 'Tiles &copy; Esri — Source: Esri, Maxar, Earthstar Geographics',
     });
     L.control.layers({ 'Map': streets, 'Satellite': satellite }).addTo(map);

     var copyIcon = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
     function grdCopyAddress(button) {
       navigator.clipboard.writeText(venue.address);
       button.textContent = '✓';
       setTimeout(function () { button.innerHTML = copyIcon; }, 1500);
     }

     var marker = L.marker([venue.lat, venue.lon]).addTo(map).bindPopup(
       '<b>' + venue.name + '</b><br>' + venue.address +
       '<button type="button" class="grd-copy" title="Copy address" aria-label="Copy address" ' +
         'onclick="grdCopyAddress(this)">' + copyIcon + '</button><br>' +
       '<a target="_blank" href="https://www.google.com/maps/dir/?api=1&destination=' + venue.lat + ',' + venue.lon + '">' +
         'Get directions (Google Maps)</a>'
     );
     if (window.innerWidth > 600) marker.openPopup();
   </script>

   <hr>