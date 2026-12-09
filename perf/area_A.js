// Uso: k6 run perf/area_A.js con la app de pruebas y sus datos base.
import http from 'k6/http';
import { check } from 'k6';

const BASE_URL = __ENV.BASE_URL || 'http://localhost:8000';
const RUTA_LOGIN = '/api/auth/login';
const USUARIO_SEED = { email: 'luis.perez@example.com', password: 'Password123' };
const ENDPOINT = `POST ${RUTA_LOGIN} con un usuario del seed(${USUARIO_SEED.email}, ${USUARIO_SEED.password})`;

// El contrato del login define HTTP 200 para credenciales correctas (CA-02.1).
http.setResponseCallback(http.expectedStatuses(200));

export const options = {
  summaryTrendStats: ['avg', 'med', 'p(90)', 'p(95)', 'p(99)', 'max'],
  noConnectionReuse: true,
  scenarios: {
    login: {
      executor: 'constant-arrival-rate',
      exec: 'login',
      rate: 2,
      timeUnit: '1s',
      duration: '1m',
      preAllocatedVUs: 5,
      maxVUs: 20,
    },
  },
  thresholds: {
    http_req_duration: ['p(95)<300'],
    http_req_failed: ['rate<0.01'],
  },
};

export function login() {
  const respuesta = http.post(`${BASE_URL}${RUTA_LOGIN}`, JSON.stringify(USUARIO_SEED), {
    headers: { 'Content-Type': 'application/json' },
    redirects: 0,
    tags: { endpoint: ENDPOINT },
  });
  check(respuesta, { 'login 200': (r) => r.status === 200 });
}
