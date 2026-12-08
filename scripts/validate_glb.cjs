// Validate exported files with the Khronos validator package.
const fs = require('node:fs');
const path = require('node:path');
const validator = require('gltf-validator');

async function main() {
  const dir = process.argv[2] || 'artifacts';
  const names = fs.readdirSync(dir).filter(n => n.endsWith('.glb')).sort();
  if (!names.length) throw new Error('No GLB files found');
  let errors = 0;
  for (const name of names) {
    const report = await validator.validateBytes(
      new Uint8Array(fs.readFileSync(path.join(dir, name))),
      {uri: name, maxIssues: 1000}
    );
    fs.writeFileSync(path.join(dir, name + '.validation.json'), JSON.stringify(report, null, 2));
    errors += report.issues.numErrors;
    console.log(JSON.stringify({file:name, errors:report.issues.numErrors, warnings:report.issues.numWarnings}));
  }
  if (errors) process.exitCode = 1;
}
main().catch(error => { console.error(error); process.exitCode = 1; });
