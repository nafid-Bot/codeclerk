from pathlib import Path
import re
import os

def search_plugin_file(query, plugin_base_path='plugin/print-invoices-packing-slip-labels-for-woocommerce'):
    """
    Search both plugin documentation and actual plugin files for relevant content.
    :param query: Search query string
    :param plugin_base_path: Base path to the plugin directory
    :return: Combined search results as string
    """
    matches = []
    max_file_matches = 2  # Limit file matches
    current_matches = 0
    
    # First search in plugin_parse.py (documentation)
    try:
        with open('plugin_parse.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Convert query terms to regex pattern
        search_terms = query.lower().split()
        patterns = [rf'\b{re.escape(term)}\b' for term in search_terms]
        
        # Search documentation
        data = eval(content)
        for hook in data.get('hooks', []):
            text = hook['text'].lower()
            if any(re.search(pattern, text) for pattern in patterns):
                matches.append(("Documentation", hook['text']))
    
    except Exception as e:
        print(f"Error searching documentation: {e}")

    # Then search actual plugin files
    try:
        for root, _, files in os.walk(plugin_base_path):
            if current_matches >= max_file_matches:
                break
                
            # Skip vendor directories and their subdirectories
            if 'vendor' in root.split(os.sep):
                continue
                
            for file in files:
                if current_matches >= max_file_matches:
                    break
                    
                if file.endswith(('.php', '.js', '.css')):
                    file_path = os.path.join(root, file)
                    try:
                        # Try different encodings
                        encodings = ['utf-8', 'latin1', 'cp1252']
                        content = None
                        
                        for encoding in encodings:
                            try:
                                with open(file_path, 'r', encoding=encoding) as f:
                                    content = f.read()
                                break  # If successful, break the encoding loop
                            except UnicodeDecodeError:
                                continue
                        
                        if content is None:
                            print(f"Warning: Could not read {file_path} with any supported encoding")
                            continue
                            
                        # Search for matches in the file content
                        for pattern in patterns:
                            if current_matches >= max_file_matches:
                                break
                                
                            matches_in_file = re.finditer(pattern, content.lower())
                            for match in matches_in_file:
                                if current_matches >= max_file_matches:
                                    break
                                    
                                # Get the context around the match (reduced context size)
                                start = max(0, content.rfind('\n', 0, match.start()) - 100)
                                end = content.find('\n', match.end() + 100)
                                if end == -1:
                                    end = len(content)
                                
                                context = content[start:end].strip()
                                relative_path = os.path.relpath(file_path, plugin_base_path)
                                matches.append((
                                    f"Plugin File: {relative_path}",
                                    context[:300]  # Limit the context length
                                ))
                                current_matches += 1

                    except Exception as e:
                        print(f"Error reading file {file_path}: {e}")
                        continue

    except Exception as e:
        print(f"Error searching plugin files: {e}")

    # Format the results
    if matches:
        formatted_results = []
        for source, content in matches:
            formatted_results.append(f"=== {source} ===\n{content}\n")
        return "\n".join(formatted_results)
    
    return '' 