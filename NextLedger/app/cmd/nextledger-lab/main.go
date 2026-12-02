// Synthetic local setup and client fixture tool. Never reuses institutional keys.
package main

import (
	"crypto/ed25519"
	"crypto/rand"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"github.com/human-centered-computing/NextLedger/app/ledger"
	"log"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
)

func fail(err error) {
	if err != nil {
		log.Fatal(err)
	}
}
func random(n int) []byte { b := make([]byte, n); _, err := rand.Read(b); fail(err); return b }
func write(path string, b []byte) {
	fail(os.MkdirAll(filepath.Dir(path), 0700))
	fail(os.WriteFile(path, b, 0600))
}
func main() {
	if len(os.Args) < 3 {
		log.Fatal("usage: nextledger-lab init|fixtures <directory>")
	}
	dir := os.Args[2]
	switch os.Args[1] {
	case "init":
		if _, err := os.Stat(filepath.Join(dir, "nodes")); !os.IsNotExist(err) {
			log.Fatal("existing state refused; archive explicitly or use another directory")
		}
		cmd := exec.Command("cometbft", "--home", filepath.Join(dir, ".init"), "testnet", "--v", "4", "--o", filepath.Join(dir, "nodes"), "--populate-persistent-peers", "--hostname-prefix", "node")
		cmd.Stdout = os.Stdout
		cmd.Stderr = os.Stderr
		fail(cmd.Run())
		admin := ed25519.NewKeyFromSeed(random(32))
		app := ed25519.NewKeyFromSeed(random(32))
		chain := "nextledger-local-" + hex.EncodeToString(random(6))
		write(filepath.Join(dir, "client/admin.key"), admin)
		write(filepath.Join(dir, "client/application.key"), app)
		raw, err := os.ReadFile(filepath.Join(dir, "nodes/node0/config/genesis.json"))
		fail(err)
		var g map[string]any
		fail(json.Unmarshal(raw, &g))
		g["chain_id"] = chain
		g["app_state"] = map[string]string{"admin_public_key": hex.EncodeToString(admin.Public().(ed25519.PublicKey))}
		raw, err = json.MarshalIndent(g, "", "  ")
		fail(err)
		for i := 0; i < 4; i++ {
			home := filepath.Join(dir, fmt.Sprintf("nodes/node%d", i))
			write(filepath.Join(home, "config/genesis.json"), raw)
			write(filepath.Join(home, "config/api.token"), []byte(hex.EncodeToString(random(32))))
			config := filepath.Join(home, "config/config.toml")
			b, err := os.ReadFile(config)
			fail(err)
			text := strings.ReplaceAll(string(b), "addr_book_strict = true", "addr_book_strict = false")
			write(config, []byte(text))
		}
		manifest, _ := json.MarshalIndent(map[string]any{"chain_id": chain, "mode": "LOCAL_SYNTHETIC_PILOT", "validators": 4, "required_votes": 3}, "", "  ")
		write(filepath.Join(dir, "manifest.json"), manifest)
		fmt.Println("Initialized four separate synthetic validator homes; private material remains in ignored runtime directories.")
	case "fixtures":
		b, err := os.ReadFile(filepath.Join(dir, "manifest.json"))
		fail(err)
		var manifest struct {
			Chain string `json:"chain_id"`
		}
		fail(json.Unmarshal(b, &manifest))
		admin, err := os.ReadFile(filepath.Join(dir, "client/admin.key"))
		fail(err)
		app, err := os.ReadFile(filepath.Join(dir, "client/application.key"))
		fail(err)
		reg := ledger.Payload{Version: 1, ChainID: manifest.Chain, Kind: ledger.Register, EventID: hex.EncodeToString(random(32)), Name: "synthetic-contribution", PublicKey: hex.EncodeToString(ed25519.PrivateKey(app).Public().(ed25519.PublicKey))}
		raw, err := ledger.Sign(reg, admin)
		fail(err)
		if _, err := os.Stat(filepath.Join(dir, "client/register.json")); os.IsNotExist(err) {
			write(filepath.Join(dir, "client/register.json"), raw)
		}
		for i := 0; i < 16; i++ {
			nonce := random(32)
			commitment, err := ledger.ContentCommitment([]byte(fmt.Sprintf("synthetic evidence %d", i)), nonce)
			fail(err)
			p := ledger.Payload{Version: 1, ChainID: manifest.Chain, Kind: ledger.Record, ApplicationID: 1, EventID: hex.EncodeToString(random(32)), Commitment: commitment}
			raw, err := ledger.Sign(p, app)
			fail(err)
			write(filepath.Join(dir, fmt.Sprintf("client/record-%d.json", i)), raw)
			write(filepath.Join(dir, fmt.Sprintf("client/nonce-%d", i)), nonce)
		}
		fmt.Println("Created signed synthetic fixtures; content nonces stay off-chain.")
	default:
		log.Fatal("unsupported command")
	}
}
