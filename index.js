const express = require('express');
const mongoose = require('mongoose');
const Apartman = require('./models/apartman');

const app = express();
app.use(express.json());

app.get('/', (req, res) => {
    res.send('Hello World!');
  });
  
  // Start the server
  const PORT = process.env.PORT || 3000;
  app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
  });

// Connect to MongoDB
const MongoClient = require('mongodb').MongoClient;

const uri = 'mongodb://localhost:27017';
const client = new MongoClient(uri);

client.connect()
  .then(() => {
    console.log('Connected to MongoDB');
    // Your code logic here
  })
  .catch(err => console.error('Error connecting to MongoDB:', err));
// Define routes
// Create Apartman
app.post('/apartmani', async (req, res) => {
    try {
        const apartman = new Apartman(req.body);
        await apartman.save();
        res.status(201).send(apartman);
    } catch (err) {
        res.status(400).send(err);
    }
});

// Read All Apartmani
app.get('/apartmani', async (req, res) => {
    try {
        const apartmani = await Apartman.find();
        res.send(apartmani);
    } catch (err) {
        res.status(500).send(err);
    }
});

// Read Apartman by ID
app.get('/apartmani/:id', async (req, res) => {
    try {
        const apartman = await Apartman.findById(req.params.id);
        if (!apartman) return res.status(404).send('Apartman not found');
        res.send(apartman);
    } catch (err) {
        res.status(500).send(err);
    }
});

// Update Apartman by ID
app.patch('/apartmani/:id', async (req, res) => {
    try {
        const apartman = await Apartman.findByIdAndUpdate(req.params.id, req.body, { new: true });
        if (!apartman) return res.status(404).send('Apartman not found');
        res.send(apartman);
    } catch (err) {
        res.status(400).send(err);
    }
});

// Delete Apartman by ID
app.delete('/apartmani/:id', async (req, res) => {
    try {
        const apartman = await Apartman.findByIdAndDelete(req.params.id);
        if (!apartman) return res.status(404).send('Apartman not found');
        res.send(apartman);
    } catch (err) {
        res.status(500).send(err);
    }
});

