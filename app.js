// When the DOM is ready
$(document).ready(() => {
    // Function to fetch and display all apartments
    const fetchApartmani = () => {
      $.get('/apartmani', (data) => {
        $('#apartmaniList').empty();
        data.forEach((apartman) => {
          $('#apartmaniList').append(`<div>${apartman.naziv}, ${apartman.adresa}, ${apartman.grad}, ${apartman.broj_osoba}, ${apartman.cijena}, ${apartman.status}</div>`);
        });
      });
    };
  
    // Call the function to fetch and display apartments
    fetchApartmani();
  
    // Handle form submission
    $('#apartmanForm').submit((event) => {
      event.preventDefault();
      
      // Get form data
      const formData = {
        naziv: $('#naziv').val(),
        adresa: $('#adresa').val(),
        grad: $('#grad').val(),
        broj_osoba: $('#broj_osoba').val(),
        cijena: $('#cijena').val(),
        status: $('#status').val(),
      };
  
      // Send POST request to create apartment
      $.post('/apartmani', formData, (data) => {
        console.log('Apartment created:', data);
        // Clear form fields
        $('#naziv').val('');
        $('#adresa').val('');
        $('#grad').val('');
        $('#broj_osoba').val('');
        $('#cijena').val('');
        $('#status').val('');
        // Fetch and display updated list of apartments
        fetchApartmani();
      });
    });
  });