/** Test-only response bridge for simulated Ingress, not the production proxy. */
async function fulfillBuffered(route, url) {
  const upstream = await route.fetch({url});
  // Do not hand the APIResponse's fetch UID to route.fulfill: Ace can cancel
  // superseded script requests while the browser is loading another theme.
  // Take an independent byte snapshot before fulfilling the intercepted route.
  const status = upstream.status();
  const headers = upstream.headers();
  const body = await upstream.body();
  return route.fulfill({status, headers, body});
}

// Keep the request context alive until responses started by a churn-heavy
// test are settled. The route itself remains installed (including denial of
// external requests) until normal browser teardown.
function createBufferedIngressProxy() {
  const pending = new Set();
  return {
    fulfill(route, url) {
      const operation = fulfillBuffered(route, url);
      pending.add(operation);
      return operation.finally(() => pending.delete(operation));
    },
    async drain() {
      while (pending.size) await Promise.all([...pending]);
    }
  };
}

module.exports = {fulfillBuffered, createBufferedIngressProxy};
