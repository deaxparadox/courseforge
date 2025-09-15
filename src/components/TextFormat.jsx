import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

export function ChatMessage({ content }) {
  return (
    <div className="max-w-2xl">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          p: ({ ...props }) => (
            <p className="mb-3 leading-relaxed t" {...props} />
          ),
          h1: ({ ...props }) => (
            <h1 className="mb-3 mt-4 text-2xl font-bold " {...props} />
          ),
          h2: ({ ...props }) => (
            <h2 className="mb-2 mt-4 text-xl font-semibold " {...props} />
          ),
          ul: ({ ...props }) => (
            <ul className="mb-3 ml-6 list-disc space-y-1" {...props} />
          ),
          ol: ({ ...props }) => (
            <ol className="mb-3 ml-6 list-decimal space-y-1" {...props} />
          ),
          li: ({ ...props }) => (
            <li className="leading-relaxed" {...props} />
          ),
        }}
      >
        {content}
      </ReactMarkdown>
    </div>
  );
}

function cleanQuotes(text) {
  return text.replace(/"(.*?)"/, '$1');
}

export function MarkdownRendererData({ content }) {
  const cleanedContent = cleanQuotes(content);

  return (
    <div className="max-w-2xl">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          p: ({ ...props }) => (
            <p className="mb-3 leading-relaxed" {...props} />
          ),
          h1: ({ ...props }) => (
            <h1 className="mb-3 mt-4 text-2xl font-bold" {...props} />
          ),
          h2: ({ ...props }) => (
            <h2 className="mb-2 mt-4 text-xl font-semibold" {...props} />
          ),
          ul: ({ ...props }) => (
            <ul className="mb-3 ml-6 list-disc space-y-1" {...props} />
          ),
          ol: ({ ...props }) => (
            <ol className="mb-3 ml-6 list-decimal space-y-1" {...props} />
          ),
          li: ({ children, ...props }) => {
            if (Array.isArray(children) && typeof children[0] === 'string') {
              const cleanedText = children[0].replace(/\"/g, '');
              const newChildren = [cleanedText, ...children.slice(1)];
              return (
                <li className="leading-relaxed" {...props}>
                  {newChildren}
                </li>
              );
            }
            return (
              <li className="leading-relaxed" {...props}>
                {children}
              </li>
            );
          },
        }}
      >
        {cleanedContent}
      </ReactMarkdown>
    </div>
  );
}

export function MarkdownRendererInitailData({ content, heading, handlePointDoubleClick }) {
  const cleanQuotes = (text) => text.replace(/"(.*?)"/, '$1');
  const cleanedContent = cleanQuotes(content);

  const renderListItem = (children, props) => {
    const isChoosingANiche = heading === 'Choosing a Niche';
    const cleanedText = children.children

    if (isChoosingANiche) {
      return (
        <li
          className="leading-relaxed cursor-pointer"
          onDoubleClick={() => handlePointDoubleClick(cleanedText)}
          {...props}
        >
          {cleanedText}
        </li>
      );
    }
    return <li className="leading-relaxed" {...props}>{cleanedText}</li>;
  };

  return (
    <div className="max-w-2xl">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          p: ({ ...props }) => (
            <p className="mb-3 leading-relaxed" {...props} />
          ),
          h1: ({ ...props }) => (
            <h1 className="mb-3 mt-4 text-2xl font-bold" {...props} />
          ),
          h2: ({ ...props }) => (
            <h2 className="mb-2 mt-4 text-xl font-semibold" {...props} />
          ),
          ul: ({ ...props }) => (
            <ul className="mb-3 ml-6 list-disc space-y-1" {...props} />
          ),
          ol: ({ ...props }) => (
            <ol className="mb-3 ml-6 list-decimal space-y-1" {...props} />
          ),
          li: renderListItem
        }}
      >
        {cleanedContent}
      </ReactMarkdown>
    </div>
  );
}