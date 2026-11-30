Programme
============

During the kick-off, the overall camp theme will be presented, camp participants will meet challenge owners, and create teams 
in which they will work during the camp.

..
    .. admonition:: Partner's presentations!

        - Find the presentation of this past event in our *Materials & Info* section here:

..                        .. button-link:: tabs/materials/opening_first_day.html
                                :color: primary
                                :shadow:
                                :align: center

                                👉 Online presentations


..
    .. admonition:: Confirmation!

        - This confirmation is needed for the *General public* to participate the opening event
        - Venue at A Grid: `room A108b and room A111a (Aalto University, Otakaari 5) <kick_off.html#venue-s-location>`_
        - **Deadline** by Friday 22nd September noon

..                        .. button-link:: https://forms.gle/9re4Gc82XVsNMdKY6
                                :color: primary
                                :shadow:
                                :align: center

                                👉 Confirm your participation here!



Detailed schedule
------------------
Refresh this website with *Ctrl + F5* for new updates.

The detailed schedule will be available closer to the event.

.. .. raw:: html

..    <div>
..        <iframe src="https://docs.google.com/document/d/e/2PACX-1vSNpzCsYFDP31ps_liZmytk55Qz2k5Ma8GVHr_o42EDCVHxWbb-u4KXHK5RgjbpyA/pub?embedded=true"
..            frameborder=0 
..            width="900" 
..            height="2000"
..            allowfullscreen="true"  
..            mozallowfullscreen="true" 
..            webkitallowfullscreen="true">
..        </iframe>
..    </div>


Venues
==================
Both Kick-off days will be held at Urban3 (building 3, 2nd floor) at Maria 01 (Lapinlahdenkatu 16, 00180 Helsinki) in Helsinki.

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
       name: 'Urban3 (building 3, 2nd floor), Maria 01',
       address: 'Lapinlahdenkatu 16, 00180 Helsinki',
       lat: 60.1670,
       lon: 24.9190,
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