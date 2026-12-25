import { claimOrder } from "../../_lib/auth.js";
export const onRequestPost = ({ request, env }) => claimOrder(request, env);
