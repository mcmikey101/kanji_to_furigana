import { useState } from "react";
import axios from "axios";
import "./App.css";

interface Token {
    surface: string;
    dict_form: string;
    has_kanji: boolean;
    pos: string;
    reading_hiragana: string;
    reading_katakana: string;
    reading_romaji: string;
}

interface FuriganaResponse {
    translation: string;
    token_metadata: Token[];
}

export default function App() {
    const [text, setText] = useState("");
    const [response, setResponse] = useState<FuriganaResponse | null>(null);

    const [showTranslation, setShowTranslation] = useState(false);
    const [showRomaji, setShowRomaji] = useState(false);
    const [showPOS, setShowPOS] = useState(false);
    const [showDictionaryForm, setShowDictionaryForm] = useState(false);

    const [loading, setLoading] = useState(false);

    async function process() {
        if (!text.trim()) return;

        setLoading(true);

        try {
            const res = await axios.post<FuriganaResponse>(
                "http://localhost:8000/furigana",
                {
                    text,
                    include_romaji: showRomaji,
                    include_pos: showPOS,
                }
            );

            setResponse(res.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="page">

            <div className="card">

                <h1>Japanese Furigana Generator</h1>

                <textarea
                    placeholder="Enter Japanese text..."
                    value={text}
                    onChange={(e) => setText(e.target.value)}
                />

                <div className="options">

                    <label>
                        <input
                            type="checkbox"
                            checked={showRomaji}
                            onChange={(e) =>
                                setShowRomaji(e.target.checked)
                            }
                        />
                        Show romaji
                    </label>

                    <label>
                        <input
                            type="checkbox"
                            checked={showPOS}
                            onChange={(e) =>
                                setShowPOS(e.target.checked)
                            }
                        />
                        Show part of speech
                    </label>

                    <label>
                        <input
                            type="checkbox"
                            checked={showDictionaryForm}
                            onChange={(e) =>
                                setShowDictionaryForm(e.target.checked)
                            }
                        />
                        Show dictionary forms
                    </label>

                </div>

                <button
                    onClick={process}
                    disabled={loading}
                >
                    {loading ? "Processing..." : "Process"}
                </button>

                {response && (
                    <>
                        <hr />

                        <h2>Output</h2>

                        <div className="output">

                            {response.token_metadata.map((token, idx) => (
                                <span key={idx} className="token">

                                    {token.has_kanji ? (
                                        <ruby>
                                            {token.surface}
                                            <rt>{token.reading_hiragana}</rt>
                                        </ruby>
                                    ) : (
                                        token.surface
                                    )}

                                    {showRomaji && (
                                        <div className="romaji">
                                            {token.reading_romaji}
                                        </div>
                                    )}

                                    {showPOS && (
                                        <div className="pos">
                                            {token.pos}
                                        </div>
                                    )}

                                    {showDictionaryForm && (
                                        <div className="dict-form">
                                            {token.dict_form}
                                        </div>
                                    )}

                                </span>
                            ))}

                        </div>

                        <button
                            className="translationButton"
                            onClick={() =>
                                setShowTranslation(!showTranslation)
                            }
                        >
                            {showTranslation
                                ? "Hide Translation"
                                : "Show Translation"}
                        </button>

                        {showTranslation && (
                            <div className="translation">
                                {response.translation}
                            </div>
                        )}
                    </>
                )}

            </div>

        </div>
    );
}