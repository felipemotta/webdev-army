import test from 'node:test';
import assert from 'node:assert/strict';
import { clamp, scrollProgress, pointerAngles } from '../primitives/motion.mjs';
test('clamp bounds', () => { assert.equal(clamp(-1), 0); assert.equal(clamp(2), 1); assert.equal(clamp(.4), .4); });
test('scroll progress, reverse and boundaries', () => { const positions = [10, 0, -500, -1000, -1100, -500, 0]; assert.deepEqual(positions.map(p => scrollProgress(p,1500,500)), [0,0,.5,1,1,.5,0]); });
test('inset and short stage', () => { assert.equal(scrollProgress(50,1000,500,50),0); assert.equal(scrollProgress(-1,500,500),1); });
test('pointer center, corners and clamp', () => { const bounds={left:10,top:20,width:100,height:100}; assert.deepEqual(pointerAngles(60,70,bounds),[0,0]); assert.deepEqual(pointerAngles(10,20,bounds),[8,-8]); assert.deepEqual(pointerAngles(1000,1000,bounds),[-8,8]); });
test('zero-sized hit area', () => assert.deepEqual(pointerAngles(1,2,{width:0,height:5}),[0,0]));
