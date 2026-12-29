var copy = require('recursive-copy');
const rimraf = require('rimraf')
var os = require('os');
var path = require('path');
var MyPackage = require('../package.json')

const modsDir = process.env.SIMS4_MODS_DIR ||
  path.join(os.homedir(), 'Documents', 'Electronic Arts', 'The Sims 4', 'Mods')
const target = path.resolve(modsDir, MyPackage.name)

rimraf(target, () => {
  copy(path.join(__dirname, `../src/${MyPackage.name}`), target, function(error, results) {
      if (error) {
          console.error('Copy failed: ' + error);
      } else {
          console.info('Copied ' + results.length + ' files');
      }
  });
})
