import { LINES } from "./CodeSample.logic";

export function CodeSample() {
  return (
    <pre className="type-code">
      <code>
        {LINES.map((tokens, index) => (
          <span key={index} className="type-code-line">
            <span className="type-code-n">{index + 1}</span>
            <span>
              {tokens.map((token, tokenIndex) =>
                token.role ? (
                  <span key={tokenIndex} className={`code-${token.role}`}>
                    {token.text}
                  </span>
                ) : (
                  token.text
                ),
              )}
            </span>
          </span>
        ))}
      </code>
    </pre>
  );
}
