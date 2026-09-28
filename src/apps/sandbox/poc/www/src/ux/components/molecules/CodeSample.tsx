"use client";

import { useCodeSample } from "./CodeSample.hook";

export function CodeSample() {
  const { host, source } = useCodeSample();

  return (
    <div className="type-code">
      <pre className="type-code-measure" aria-hidden="true">
        {source}
      </pre>
      <div ref={host} className="type-code-editor" />
    </div>
  );
}
