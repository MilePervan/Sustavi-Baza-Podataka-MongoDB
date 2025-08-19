const mongoose = require('mongoose');

const apartmanSchema = new mongoose.Schema({
    naziv: String,
    adresa: String,
    grad: String,
    broj_osoba: Number,
    cijena: Number,
    status: String
});

module.exports = mongoose.model('Apartman', apartmanSchema);