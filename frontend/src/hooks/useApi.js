import { useEffect, useState } from "react";
import api, { getErrorMessage } from "../services/api";

/**
 * GET `path` with optional query `params` and track { data, loading, error }.
 * The request re-runs when path, params or `reloadKey` change.
 */
export default function useApi(path, params = null, reloadKey = 0) {
  const paramsKey = JSON.stringify(params ?? {});
  const requestKey = `${path}?${paramsKey}#${reloadKey}`;

  const [result, setResult] = useState({ key: null, data: null, error: "" });

  useEffect(() => {
    let cancelled = false;

    api
      .get(path, { params: JSON.parse(paramsKey) })
      .then((response) => {
        if (!cancelled) setResult({ key: requestKey, data: response.data, error: "" });
      })
      .catch((error) => {
        if (!cancelled) {
          setResult({
            key: requestKey,
            data: null,
            error: getErrorMessage(error, "Unable to load data right now."),
          });
        }
      });

    return () => {
      cancelled = true;
    };
  }, [path, paramsKey, requestKey]);

  // Still waiting while the stored result belongs to an older request.
  const loading = result.key !== requestKey;

  return { data: result.data, loading, error: loading ? "" : result.error };
}
