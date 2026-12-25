import { authMe } from "../../_lib/auth.js";
export const onRequestGet = ({ request, env }) => authMe(request, env);
