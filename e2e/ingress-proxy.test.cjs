const {test} = require('node:test');
const assert = require('node:assert/strict');
const {fulfillBuffered, createBufferedIngressProxy} = require('./ingress-proxy.cjs');

test('simulated Ingress snapshots the response before fulfilment, without a fetch UID', async () => {
  for (const status of [200, 404]) {
    const headers = {'content-type': 'application/octet-stream', 'cache-control': 'no-store'};
    const body = Buffer.from([0, 0xff, 0x80, 0x41]);
    let disposed = false;
    const upstream = {
      status: () => {assert.equal(disposed, false); return status;},
      headers: () => {assert.equal(disposed, false); return headers;},
      body: async () => {assert.equal(disposed, false); disposed = true; return body;}
    };
    const route = {
      fetch: async options => {
        assert.deepEqual(options, {url: 'http://127.0.0.1:3218/vendor/asset.js'});
        return upstream;
      },
      fulfill: async options => {
        assert.equal(disposed, true);
        assert.deepEqual(options, {status, headers, body});
        assert.equal('response' in options, false);
        return 'fulfilled';
      }
    };
    assert.equal(await fulfillBuffered(route, 'http://127.0.0.1:3218/vendor/asset.js'), 'fulfilled');
  }
});

test('simulated Ingress propagates fetch, body and fulfilment errors', async () => {
  for (const stage of ['fetch', 'body', 'fulfill']) {
    const failure = new Error(stage);
    let fulfilled = false;
    const route = {
      fetch: async () => {
        if (stage === 'fetch') throw failure;
        return {status: () => 200, headers: () => ({}), body: async () => {
          if (stage === 'body') throw failure;
          return Buffer.alloc(0);
        }};
      },
      fulfill: async () => {fulfilled = true; throw failure;}
    };
    await assert.rejects(fulfillBuffered(route, 'http://127.0.0.1:3218/'), error => error === failure);
    assert.equal(fulfilled, stage === 'fulfill');
  }
});

test('drain waits for in-flight body and route fulfilment before teardown', async () => {
  const proxy = createBufferedIngressProxy();
  let releaseBody, releaseFulfilment, complete = false;
  const bodyGate = new Promise(resolve => { releaseBody = resolve; });
  const fulfilmentGate = new Promise(resolve => { releaseFulfilment = resolve; });
  const route = {
    fetch: async () => ({status: () => 200, headers: () => ({}), body: async () => {
      await bodyGate;
      return Buffer.from('ok');
    }}),
    fulfill: async () => { await fulfilmentGate; complete = true; }
  };
  const operation = proxy.fulfill(route, 'http://127.0.0.1:3218/');
  let drained = false;
  const draining = proxy.drain().then(() => { drained = true; });
  await Promise.resolve();
  assert.equal(drained, false);
  releaseBody();
  await Promise.resolve();
  assert.equal(drained, false);
  releaseFulfilment();
  await Promise.all([operation, draining]);
  assert.equal(complete, true);
  assert.equal(drained, true);
});
