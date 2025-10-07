const fs = require('fs');
const path = require('path');

// Load the logic by executing app.js in Node's context
const appPath = path.join(__dirname, '..', 'app.js');
const code = fs.readFileSync(appPath, 'utf-8');
const moduleExports = {};
const moduleShim = { exports: moduleExports };

// Execute in a function scope to get module.exports
const fn = new Function('module', code);
fn(moduleShim);
const { computeAxes, computeType, paginate, QUESTIONS } = moduleShim.exports;

describe('Logic — scoring & pagination', () => {
  test('paginate returns correct number of pages', () => {
    const pages = paginate([1,2,3,4,5,6], 2);
    expect(pages.length).toBe(3);
    expect(pages[0]).toEqual([1,2]);
  });

  test('computeAxes neutral answers -> zeros', () => {
    const neutral = Array.from({length: QUESTIONS.length}, ()=>3);
    const axes = computeAxes(neutral);
    expect(axes.EI).toBe(0);
    expect(axes.SN).toBe(0);
    expect(axes.TF).toBe(0);
    expect(axes.JP).toBe(0);
    expect(computeType(axes)).toBe('ESTJ'); // convention: >=0 vers E/S/T/J
  });

  test('more extraversion answers -> E*', () => {
    const answers = Array.from({length: QUESTIONS.length}, ()=>3);
    // boost first EI questions to 5
    [0,2,16].forEach(i=> answers[i] = 5);
    const axes = computeAxes(answers);
    expect(axes.EI).toBeGreaterThan(0);
    const type = computeType(axes);
    expect(type[0]).toBe('E');
  });
});

