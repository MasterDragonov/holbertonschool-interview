#!/usr/bin/node
const request = require('request');

const movieId = process.argv[2];
const url = `https://swapi.dev/api/films/${movieId}/`;

function fetchUrl (targetUrl) {
  return new Promise((resolve, reject) => {
    request(targetUrl, (error, response, body) => {
      if (error) {
        reject(error);
      } else {
        resolve(JSON.parse(body));
      }
    });
  });
}

async function printCharacters () {
  if (!movieId) {
    return;
  }

  try {
    const filmData = await fetchUrl(url);
    const characterUrls = filmData.characters || [];
    const characterPromises = characterUrls.map((charUrl) => fetchUrl(charUrl));
    const characters = await Promise.all(characterPromises);

    for (const character of characters) {
      console.log(character.name);
    }
  } catch (err) {
    console.error(err);
  }
}

printCharacters();
